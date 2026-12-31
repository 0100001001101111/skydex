"""Unseeded search for two cool-star spectra in HIP 4754. All speeds in km/s."""
import argparse
import csv
import os
from pathlib import Path
import tempfile

os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from scipy.ndimage import maximum_filter1d, shift
from scipy.optimize import least_squares
from scipy.signal import correlate
from extract import DATES, ROOT, extract

PX = 4.28
LAGS = np.arange(-80, 81)
WEIGHT = np.array([.5, 1, 1, 1, .6, .5])  # orders 50 through 45
# Topocentric velocities at the epochs of HD 186760 and GL 402.
HOT, COOL = -34.726, -27.857


def combine(y, atm):
    ft = np.fft.rfft(y, axis=-1)
    f = np.arange(ft.shape[-1])
    taper = (1 - np.exp(-((f-66)/9)**6)) * np.exp(-(f/230)**10)
    spec = np.mean(np.clip(np.fft.irfft(ft*taper), -.08, .055), axis=0)
    good = maximum_filter1d(abs(atm[2:]), size=7) < .025
    good[:, :135] = good[:, 880:] = False
    good[2, :275] = good[3, :212] = False
    good[1] = False
    good[1, 115:900] = True
    return np.clip(spec, -.052, .034)*good


def norm(a):
    return a/(np.linalg.norm(a, axis=-1, keepdims=True) + 1e-8)


def move(a, delta):
    return np.array([shift(row, delta, order=3, mode='nearest') for row in a])


def primary_lag(spec, template):
    cc = np.average([correlate(a, b) for a, b in zip(norm(spec), norm(template))],
                    weights=WEIGHT, axis=0)
    p = 973 + np.argmax(cc[973:1039])
    return p-1023 + .5*(cc[p-1]-cc[p+1])/(cc[p-1]+cc[p+1]-2*cc[p])


def scan(data, bright, cool, weight=WEIGHT):
    # Project out the bright-star spectrum and its derivative per order,
    # applying the identical projection to every trial cool-star template.
    w = weight / (np.std(data, axis=1) + .001)
    a = data.copy()
    t = np.array([np.roll(cool, n, axis=-1) for n in LAGS])
    for j, line in enumerate(bright):
        q = np.linalg.qr(np.column_stack((line, np.gradient(line))))[0]
        a[j] -= q @ (q.T @ a[j])
        t[:, j] -= (t[:, j] @ q) @ q.T
    t = (t*w[None, :, None]).reshape(len(LAGS), -1)
    a = norm((a*w[:, None]).ravel())
    unit = norm(t)
    r = unit @ a
    cov = unit @ unit.T
    # Positive amplitudes, searching the entire grid for both peaks.
    numer = r[:, None] - cov*r[None, :]
    valid = (LAGS[None, :]-LAGS[:, None] >= 4) & (numer > 0) & (numer.T > 0)
    score = (r[:, None]**2 + r[None, :]**2 - 2*cov*r[:, None]*r[None, :])
    score /= np.maximum(1-cov**2, .001)
    score[~valid] = 0
    pair = LAGS[list(np.unravel_index(score.argmax(), score.shape))]
    # A single rotating dwarf can broaden the spectrum. Compare matched
    # filters with a linear limb-darkening coefficient of 0.6 at all lags.
    broad = r.max()**2
    for radius in range(1, 21):
        u = np.maximum(0., 1-((LAGS[:, None]-LAGS[None, :])/radius)**2)
        kernel = .8*np.sqrt(u) + .3*np.pi*u
        kernel[abs(LAGS) > 80-radius] = 0
        # Work in the Gram matrix to avoid making full trial spectra again.
        k = kernel * np.linalg.norm(t, axis=1)[None, :]
        width = np.sqrt(np.maximum(1e-20, np.sum((k @ cov)*k, axis=1)))
        broad = max(broad, np.max((k @ r)/width)**2)
    return pair, LAGS[r.argmax()], r, 100*(score.max()-broad)/(1-broad)


def refine(data, bright, cool, start):
    w = WEIGHT / (np.std(data, axis=1) + .001)
    def residual(z):
        models = [move(bright, z[0])] + [move(cool, lag) for lag in z[1:]]
        res = []
        for j, y in enumerate(data):
            A = np.stack([m[j] for m in models], axis=1)
            amp = np.linalg.lstsq(A, y, rcond=None)[0]
            res.append((y - A @ amp)[120:900]*w[j])
        return np.ravel(res)
    z = np.r_[0., start]
    return least_squares(residual, z, bounds=(z-2.1, z+2.1)).x


def write(folder, name, rows):
    with (folder / name).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def run(raw, folder):
    meas, tests, curves = [], [], []
    def merge(y):
        return combine(y, raw['atm'])
    f, h, cool = (merge(raw[k]) for k in ('f', 'h', 'm'))
    for date in DATES:
        jd, bary = raw['visit'+date]
        obs = raw[date]
        data = merge(obs)
        df, dh = primary_lag(data, f), primary_lag(data, h)
        # 15.2 pixels aligns the two standards. It affects the reported
        # bright-star zero point only, never the fit to either cool peak.
        center = (df + dh + 15.2)/2
        bright = move(h, dh) + .5*move(f, df)
        m = 2*(len(obs)//4)  # disjoint complete nod pairs, no shared difference
        selections = [
            ('full', data, WEIGHT),
            ('first', merge(obs[:m]), WEIGHT),
            ('last', merge(obs[-m:]), WEIGHT),
            ('order49', data, WEIGHT * [0, 1, 0, 0, 0, 0]),
            ('without49', data, WEIGHT * [1, 0, 1, 1, 1, 1]),
            ('core', merge(raw['core'+date]), WEIGHT),
            ('reverse', data, WEIGHT)
        ]
        grid = {}
        for tag, part, w in selections:
            template = cool[:, ::-1] if tag == 'reverse' else cool
            pair, one, profile, gain = scan(part, bright, template, w)
            grid[tag] = pair
            tests.append(dict(date=date, test=tag, lag1=pair[0], lag2=pair[1],
                              one_lag=one, gain_vs_rotation_pct=round(gain, 3)))
            if tag == 'full':
                single = one
                for lag, value in zip(LAGS, profile):
                    curves.append(dict(date=date, velocity=round(lag*PX+bary+COOL, 3),
                                       correlation=round(value, 6)))
        # Descriptive consistency flag, chosen after inspection. A forced
        # double fit is not evidence if the second peak moves across splits.
        stable = all(abs(grid[tag]-grid['full']).max() <= 1
                     for tag in ('first', 'last', 'core'))
        z = refine(data, bright, cool, grid['full'] if stable else [single])
        primary = (center+z[0])*PX + bary + HOT
        v = np.sort(z[1:]*PX + bary + COOL)
        meas.append(dict(date=date, jd=round(jd, 6), exposures=len(obs),
                         primary=round(primary, 3), blue=round(v[0], 3) if stable else '',
                         red=round(v[1], 3) if stable else '', center=round(v.mean(), 3),
                         separation=round(v[1]-v[0], 3) if stable else ''))
    write(folder, 'measurements.csv', meas)
    write(folder, 'grid.csv', tests)
    write(folder, 'profiles.csv', curves)
    return meas


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, help='KOA raw FITS folder (downloads missing files)')
    parser.add_argument('--out', type=Path, default=Path('hip4754-out'))
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as temp:
        result = run(extract(args.cache or Path(temp)), args.out)
    for row in result:
        print(row)
