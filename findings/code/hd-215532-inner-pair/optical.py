"""Evaluate the independent ESO HARPS forecast from the early Gaia orbit.

Run after hd215532.py. For the planned test the orbit is held fixed and
the optical spectra are analyzed in 20 disjoint wavelength blocks.
"""

import argparse, csv, json
from functools import lru_cache
from io import BytesIO
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.io import fits
from astropy.time import Time
from astropy.utils import iers
from astropy import units as u
from scipy.ndimage import gaussian_filter1d as gs, map_coordinates
from scipy.signal import find_peaks
from scipy.fft import rfft, irfft
from scipy.optimize import least_squares
from iron import HERE, fetch, observation

iers.conf.auto_download = False
C = c = 299792.458
cache = None
base = "PHOENIX-ACES-AGSS-COND-2011"
ph = "https://phoenix.astro.physik.uni-goettingen.de/data/v1.0/HiResFITS/"
standards = {
    "HD146233": (
        "ADP.2018-02-27T01:03:13.327",
        "5977cfc9d7e8ec63459a9d11d68a49568d079475621ec8521445933e98b91705",
    ),
    "HD10700": (
        "ADP.2019-12-10T01:12:08.994",
        "218fa761e4cbb69b01183362470a0a4ed6c751eb3c3f9d5a4f83f82313e490a0",
    ),
}


def models():
    for name, file, digest in [
        (
            "phwave.fits",
            "WAVE_" + base + ".fits",
            "9befb317a6d37bf8cf031e9ef1ba8a942f2f13786c953348f437aaffadf60f73",
        ),
        (
            "ph5400.fits",
            base + "/Z-0.0/lte05400-4.50-0.0." + base + "-HiRes.fits",
            "a05f2f5d84855a321bf044c2134fbd3ffbe5bbb84215aa2e58a2130236fc5f79",
        ),
    ]:
        fetch(ph + file, cache / name, digest)


@lru_cache(maxsize=2)
def ref(name):
    dp, digest = standards[name]
    buf = fetch(
        "https://dataportal.eso.org/dataPortal/file/" + dp,
        cache / (dp.replace(":", "-") + ".fits"),
        digest,
    )
    with fits.open(BytesIO(buf), memmap=False) as t:
        if t[0].header["SPECSYS"] != "BARYCENT":
            raise ValueError("Expected barycentric velocities")
        w, y = (np.array(t[1].data[k][0], float) for k in ("WAVE", "FLUX"))
    return np.stack(transform(w, y))


def forecast_velocities(t, z):
    g, ka, kbc, pin, ph, kb, kc, h, c, P, tp, e, w = z[:13]
    E0 = 2 * np.pi * (t - (2457936.875 - 2455197.5 + tp)) / P
    E = E0.copy()
    for _ in range(10):
        E -= (E - e * np.sin(E) - E0) / (1.0 - e * np.cos(E))
    q = np.sqrt(1.0 - e**2)
    nu = np.arctan2(q * np.sin(E), np.cos(E) - e)
    omega = np.deg2rad(w)
    f = np.cos(nu + omega) + e * np.cos(omega)
    delay = (
        -kbc
        * P
        * q
        / (2 * np.pi * C)
        * ((np.cos(E) - e) * np.sin(omega) + q * np.sin(E) * np.cos(omega))
    )
    theta = 2 * np.pi * ((t - delay - 2300.0) / pin) + ph
    u = np.cos(theta) + h * np.cos(2.0 * theta) + c * np.sin(2.0 * theta)
    return np.column_stack([g + ka * f, g - kbc * f + kb * u, g - kbc * f - kc * u])


def forecasts(out, rows):
    s = SkyCoord(341.77877258749834 * u.deg, -60.076049703368156 * u.deg)
    loc = EarthLocation.from_geodetic(-70.7346 * u.deg, -29.2584 * u.deg, 2400 * u.m)
    t0 = Time(
        np.array([float(i["mjd_obs"]) + float(i["exptime"]) / 172800 for i in rows]),
        format="mjd",
        scale="utc",
        location=loc,
    )
    tb = (t0.tdb + t0.light_travel_time(s)).tcb.jd - 2455197.5
    cfg = json.loads((out / "fit.json").read_text())
    z = np.array(cfg["z"])
    v = forecast_velocities(tb, z)
    reference = pd.read_csv(HERE / "forecast-harps.csv")
    if list(reference.dp_id) != [r["dp_id"] for r in rows] or not np.allclose(
        v, reference[["A", "B", "C"]], atol=0.02
    ):
        raise ValueError("Check the Gaia-only fit before comparing to HARPS")
    # Use the original rounded forecasts to keep the optical test exactly reproducible.
    return reference[["A", "B", "C"]].to_numpy()


bands = [
    (4380, 4470),
    (4470, 4560),
    (4560, 4650),
    (4650, 4740),
    (4740, 4810),
    (4920, 5000),
    (5000, 5080),
    (5080, 5160),
    (5200, 5290),
    (4300, 4370),
    (5380, 5470),
    (5470, 5560),
    (5585, 5680),
    (5680, 5770),
    (5975, 6060),
    (6060, 6150),
    (6150, 6240),
    (6395, 6490),
    (6620, 6710),
    (6710, 6800),
]
step = 0.5
k = np.arange(-400, 401)
v = k * step


def air(x):
    s = (1.0e4 / x) ** 2
    return x / (1 + 0.0000834254 + 0.02406147 / (130 - s) + 0.00015998 / (38.9 - s))


@lru_cache(maxsize=3)
def model(temp=5400):
    x = fits.getdata(cache / "phwave.fits").astype(float)
    y = fits.getdata(cache / ("ph%d.fits" % temp)).astype(float)
    pick = (x > 4200) & (x < 7000)
    w = air(x[pick])
    f = y[pick]
    return np.stack(transform(w, f, model=True))


def transform(w, f, model=False):
    out = []
    # Each interval origin defines 7200 log-wavelength samples at 0.5 km/s.
    for a, b in bands:
        x = a * np.exp(step * np.arange(7200) / c)
        mask = (w > a - 0.25) & (w < x[-1] + 0.3) & (f > 0) & np.isfinite(f)
        assert mask.sum() > 2000 and np.max(np.diff(w[mask])) < 0.15
        y = np.interp(x, w[mask], f[mask])
        if model:
            y = gs(y, 1.7 / step)
        y = np.clip(y / gs(y, 95.0 / step, truncate=3), 0, 1.50)
        s = gs(y, 34.0 / step, truncate=3) - y
        s[:310] = s[-310:] = 0.0
        out.append(s)
    return out


def ccf(Y, M=None):
    if M is None:
        M = model()
    F = rfft(Y, axis=1) * rfft(M, axis=1).conj()
    return irfft(F, axis=1)[:, k] / (M**2).sum(axis=1, keepdims=True)


def score(S):
    s = S.mean(axis=0)
    side = s[abs(v) >= 112]
    loc = np.median(side)
    noise = np.std(side, ddof=1)
    ix = find_peaks(s, distance=11, prominence=max(0.012, 6 * noise))[0]
    ix = ix[(abs(v[ix]) < 107) & (s[ix] - loc > 0.025)]
    ix = ix[np.argsort(-s[ix])]
    vx = v[ix] + step * 0.5 * (s[ix - 1] - s[ix + 1]) / (s[ix - 1] + s[ix + 1] - 2 * s[ix])
    return vx, s[ix] - loc, noise


def sim(l, dv, weights, broad=(3, 6, 5), noise=0.0167, seed=3000):
    arr = 0
    for i in range(len(weights)):
        Y, rv = l[i % 2]
        arr = arr + weights[i] * gs(
            np.roll(Y, round((dv[i] - rv) / step), axis=1), broad[i] / step, axis=1
        )
    return arr + np.random.default_rng(seed).normal(0, noise, arr.shape)


def getl():
    l = []
    for name in ("HD10700", "HD146233"):
        Y = ref(name)
        p, a, n = score(ccf(Y))
        l.append((Y, p[0]))
    return l


vel = v[abs(v) <= 110.0]


@lru_cache(maxsize=2)
def responses(use=0):
    # One standard, not a combination of known target spectra. Use empirical response to avoid line wavelength errors.
    if use == 0:
        z = model()
    elif use == 1:
        z = ref("HD146233")
    else:
        z = ref("HD10700")
    rr = score(ccf(z))[0][0]
    q = ccf(z)
    a = np.arange(0, 16.001, 0.25)
    Z = q.mean(axis=0)
    mats = np.array([gs(Z, i / step) if i else Z for i in a])
    return rr, mats


def draw(t, shapes):
    rv, M = shapes
    R = t.reshape(-1, 3)
    vals = map_coordinates(
        M,
        [
            np.repeat((R[:, 1] / 0.25)[:, None], len(vel), axis=1),
            ((vel + rv - R[:, 0, None]) / step) + 400,
        ],
        order=1,
        mode="nearest",
        prefilter=False,
    )
    return R[:, 2, None] * vals


def ycore(S):
    return S[:, abs(v) <= 110]


def fit(S, dv, key=0, radius=8):
    Q = responses(key)
    target = ycore(S).mean(axis=0)
    n = len(dv)

    def fun(r):
        z = draw(r, Q).sum(axis=0) - target
        return z - z.mean()

    lb = np.c_[dv - radius, np.zeros(n) + 0.05, np.zeros(n)].ravel()
    ub = np.c_[dv + radius, np.ones(n) * 15.9, np.ones(n) * 1.5].ravel()
    best = 1e10
    for s in [3.0, 8.0]:
        p = np.c_[dv, np.full(n, s), np.full(n, 0.30)].ravel()
        sol = least_squares(
            fun, p, bounds=(lb, ub), diff_step=0.0001, ftol=1.0e-8, xtol=1.0e-8, max_nfev=100
        )
        if sol.cost < best:
            out = sol.x.reshape(-1, 3)
            best = sol.cost
    return out, 2 * best


def addone(S, dv, key=0):
    # Leave one spectrum out and measure the residual response amplitude in 20 non-overlapping bands.
    R, cost = fit(S, dv, key)
    W = responses(key)
    results = []
    for j in range(len(dv)):
        r, c0 = fit(S, np.delete(dv, j), key)
        P = draw(r, W)
        B = draw(R[j], W)[0]
        # Test unique improvement after removing the best pair, allowing each band its own scaling.
        X = np.column_stack([np.ones(len(B)), P.T])
        Y = ycore(S)
        A = Y - (X @ np.linalg.lstsq(X, Y.T, rcond=None)[0]).T
        B = B - X @ np.linalg.lstsq(X, B, rcond=None)[0]
        amp = A @ B / max(np.sqrt(B @ B), 1e-8)
        # Also get blind local maximum of pair-subtracted residual.
        G = A.mean(axis=0)
        where = abs(vel - dv[j]) < 14
        m = vel[where][np.argmax(G[where])]
        results.append(
            [
                R[j, 0] - dv[j],
                *R[j],
                m,
                np.sum(amp > 0),
                amp.mean() / max(amp.std(ddof=1) / np.sqrt(len(amp)), 1e-7),
                1.0 - cost / c0,
                amp.mean(),
            ]
        )
    return np.array(results)


def judge(out):
    a = pd.read_csv(out / "measured.csv")
    assert len(a) == 66
    for key in [0, 1]:
        r = a[a.key == key]
        x = r[r.i < 8].copy()
        x["ok"] = (
            (x.err.abs() <= 6)
            & (x.npositive >= 16)
            & (x.ratio >= 4)
            & (x.gain >= 0.35)
            & (x.scale >= 0.045)
        )
        n = x.groupby("i").ok.all().sum()
        z = r.pivot(index="i", columns="star", values="rv")
        d = z.iloc[6:8].mean() - z.iloc[:2].mean()
        print(
            key,
            "all triplet passes",
            n,
            "shifts",
            d.to_numpy(),
            "verify",
            bool(n >= 6 and abs(d.A) < 3.0 and d.B >= 4 and d.C <= -4),
        )
        print("worst first eight quality cuts")
        print(
            x.groupby("star").agg(
                {
                    "npositive": "min",
                    "ratio": "min",
                    "gain": "min",
                    "scale": "min",
                    "err": lambda j: abs(j).max(),
                }
            )
        )
        print(z.round(2))
        if key == 0 and not (n >= 6 and abs(d.A) < 3.0 and d.B >= 4 and d.C <= -4):
            raise SystemExit("Primary optical test failed")


def calibration(out, vpred):
    templates = getl()
    trials = []
    for n in (1, 2, 3):
        for i, dv in enumerate(vpred[:8]):
            arr = sim(templates, dv, [0.48, 0.33, 0.19][:n], noise=1.0 / 60, seed=31000 + i)
            stats = addone(ccf(arr), dv, 0)
            for j in range(3):
                trials.append([n, i, "ABC"[j], *stats[j]])
    pd.DataFrame(trials, columns=["injected", "i", "star", *FIELD]).to_csv(
        out / "optical-controls.csv", index=False
    )


FIELD = ["err", "rv", "width", "scale", "res_peak", "npositive", "ratio", "gain", "amp"]


def run(out):
    global cache
    cache = out / "archive"
    with (HERE / "harps-manifest.csv").open() as fp:
        rows = list(csv.DictReader(fp))
    vpred = forecasts(out, rows)
    models()
    calibration(out, vpred)
    obs = []
    for i, (r, dv) in enumerate(zip(rows, vpred)):
        w, y, mid = observation(r, cache)
        S = ccf(np.stack(transform(w, y)))
        for key in [0, 1]:
            stats = addone(S, dv, key)
            for j in range(3):
                obs.append([i, r["dp_id"], key, "ABC"[j], dv[j], *stats[j]])
    result = pd.DataFrame(obs, columns=["i", "dp_id", "key", "star", "predicted", *FIELD])
    result.to_csv(out / "measured.csv", index=False, float_format="%.9f")
    judge(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results"))
    run(parser.parse_args().out)
