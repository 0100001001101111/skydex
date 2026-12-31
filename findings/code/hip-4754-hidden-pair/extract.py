"""Download public NIRSPEC exposures and extract six orders in two apertures."""
import csv
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits
from astropy.time import Time
from astropy.utils import iers
from astropy import units as u
from scipy.ndimage import gaussian_filter1d as smooth, map_coordinates, median_filter
from scipy.optimize import least_squares
from scipy.signal import correlate, find_peaks

ROOT = Path(__file__).resolve().parent
with (ROOT / 'frames.csv').open() as f:
    FRAMES = list(csv.DictReader(f))
TARGET = 'BD +15 150'
DATES = sorted({r['koaid'][3:11] for r in FRAMES if r['object'] == TARGET})
X = np.arange(1024)
KOA = 'https://koa.ipac.caltech.edu/cgi-bin/getKOA/nph-getKOA'
iers.conf.auto_download = False


def fetch(cache, row):
    dest = cache / row['koaid']
    if dest.exists():
        return
    reply = requests.get(KOA, params={'return_mode': 'json', 'filehand': row['filehand']},
                         timeout=90)
    reply.raise_for_status()
    if not reply.content.startswith(b'SIMPLE') or len(reply.content) % 2880:
        raise ValueError(f'No valid FITS response for {dest.name}')
    dest.write_bytes(reply.content)


def extract_order(image, flat, y0, narrow):
    # Follow the positive trace of this difference image in 64-pixel sections.
    centers = []
    bins = np.arange(32, 1024, 64)
    for j in bins:
        rows = np.arange(max(0, y0 - 23), min(y0 + 24, 1024))
        cut = np.median(image[rows, j - 32:j + 32], axis=1)
        w = np.maximum(cut, 0) * (abs(rows - rows[np.argmax(cut)]) <= 5)
        centers.append(np.average(rows, weights=w))
    center = np.polyval(np.polyfit(bins, centers, 2), X)
    offsets = np.arange(-6, 7)[:, None]
    y = np.clip(np.round(center).astype(int) + offsets, 0, 1023)
    response = flat[y, X].astype(float)
    ref = median_filter(response, size=(5, 5))
    bad = (abs(response - ref) > .32 * ref) | (ref < 100)
    flux = image[y, X] / np.maximum(response, 1000)
    for line, mask in zip(flux, bad):
        line[mask] = np.interp(X[mask], X[~mask], line[~mask]) if (~mask).any() else 0
    local = median_filter(np.nan_to_num(flux), size=(1, 5))
    flux = np.where(abs(flux - local) > .55 * np.maximum(local, .006), local, flux)
    if narrow:
        w = np.exp(-.5 * (y - center)**2) * (abs(offsets) <= 1)
    else:
        w = np.exp(-.5 * ((y - center) / 2.8)**2)
    result = np.sum(w * flux, axis=0)
    result /= smooth(median_filter(result, 13), 22)
    return result - smooth(result, 10)


def lag(y, ref):
    z = y.copy()
    z[:60] = z[-60:] = 0
    cc = correlate(z, ref)
    i = 968 + np.argmax(cc[968:1078])
    return i - 1023 + .5 * (cc[i-1] - cc[i+1]) / (cc[i-1] + cc[i+1] - 2*cc[i])


def shifted(line, delta):
    return map_coordinates(line, [X - delta], order=3, mode='nearest')


def register(y, ref, offset, j):
    ok = (X > 65) & (X < 950)
    if j in (4, 5):
        ok &= X < (280 if j == 4 else 220)
    def score(d):
        return np.sum((np.clip(y, -.18, .12) * np.roll(ref, d))[ok])
    best = max(range(round(offset)-5, round(offset)+6), key=score)
    def residual(p):
        return (y - shifted(ref, p[0] + p[1]*(X-512)/512) * p[2])[ok]
    return least_squares(residual, [best, 0, 1.],
                         bounds=([best-2., -4., .07], [best+2., 4., 2.]),
                         loss='soft_l1', f_scale=.025, max_nfev=25).x


def clean(spec, atm, regs=None):
    spec = np.nan_to_num(spec)
    spec[:, :45] = spec[:, 955:] = 0
    if regs is None:
        offset = lag(np.clip(spec[0], -.2, .12), atm[0])
        regs = np.array([register(g, a, offset, j) if j != 3 else [0, 0, 0]
                         for j, (g, a) in enumerate(zip(spec, atm))])
        # Orders 49 and 47 have limited leverage on the atmospheric shift.
        for j in (5, 3):
            regs[j, :2] = .5 * (regs[j-1, :2] + regs[j+1, :2])
            regs[j, 2] = regs[j-1, 2]
    out = []
    for j in range(2, 8):
        d, stretch, scale = regs[j]
        z = shifted(spec[j], -d - stretch*(X-512+d)/512) - scale * atm[j]
        z -= smooth(z, 6)
        z[:100] = z[920:] = 0
        out.append(z)
    return np.array(out), regs


def extract(cache):
    cache.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda row: fetch(cache, row), FRAMES))

    def files(date, name):
        return [r for r in FRAMES if r['koaid'][3:11] == date and r['object'] == name]

    def images(date, name):
        return [fits.getdata(cache / r['koaid']).astype(float) for r in files(date, name)]

    def spectra(date, name, narrow=False):
        dark_date = date if date != '20031105' else '20030908'
        flat = (np.median(images(date, 'flats - lamps ON'), axis=0)
                - np.median(images(dark_date, 'darks - lamps OFF'), axis=0))
        data = images(date, name)
        out = []
        for i, frame in enumerate(data):
            diff = frame - data[i ^ 1]
            profile = np.median(diff[:, 485:540], axis=1)
            peaks = find_peaks(profile, distance=70, prominence=max(profile)*.12)[0]
            peaks = np.sort(peaks[np.argsort(profile[peaks])[-9:]])[-8:]
            if len(peaks) != 8:
                raise ValueError((date, name, i, peaks))
            out.append([extract_order(diff, flat, yp, narrow) for yp in peaks])
        return np.array(out)

    a0 = np.clip(np.nan_to_num(spectra(DATES[0], 'HD 25152 (A0)')), -.21, .11)
    atm = np.array([np.median([shifted(a, -lag(a, order[0])) for a in order], axis=0)
                    for order in a0.transpose(1, 0, 2)])
    out = {'atm': atm}
    for key, date, name in [('m', '20031105', 'GL 402'), ('f', DATES[0], 'HD 186760(F8)'),
                            ('h', '20030614', 'HD 106516')]:
        out[key] = np.array([clean(s, atm)[0] for s in spectra(date, name)])
    keck = EarthLocation.from_geodetic(-155.4783, 19.826, 4145)
    coord = SkyCoord(15.277*u.deg, 16.372*u.deg)
    for date in DATES:
        full = [clean(s, atm) for s in spectra(date, TARGET)]
        out[date] = np.array([pair[0] for pair in full])
        core = spectra(date, TARGET, narrow=True)
        out['core'+date] = np.array([clean(s, atm, p[1])[0] for s, p in zip(core, full)])
        jd_v = []
        for row in files(date, TARGET):
            time = Time(f"{date[:4]}-{date[4:6]}-{date[6:]}T{row['utc']}", scale='utc')
            time += float(row['elaptime'])/2*u.s
            v = coord.radial_velocity_correction(obstime=time, location=keck)
            jd_v.append([time.jd, v.to_value(u.km/u.s)])
        out['visit'+date] = np.mean(jd_v, axis=0)
    return out
