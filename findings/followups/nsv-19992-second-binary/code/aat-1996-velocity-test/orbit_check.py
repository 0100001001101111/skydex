"""Refit the visible star in the proposed second binary of NSV 19992.

Only the times and single-epoch velocities enter this fit. It is local to the
reported period. The --scan option searches a broad interval without this seed.
Usage: python orbit_check.py [--scan] [--recovered recovered.csv]
"""

import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares, brentq
from scipy.signal import find_peaks

HERE = Path(__file__).resolve().parent
GM_SUN = 1.3271244e20  # IAU nominal, SI
KEYS = [
    "period (d)",
    "eccentricity",
    "Tperi (HJD UTC - 2400000.5)",
    "gamma at 56800 (km/s)",
    "K (km/s)",
    "omega (deg)",
    "drift (km/s per 100 d)",
    "mass function (solar masses)",
]


def read(file):
    with open(file, encoding="utf8") as stream:
        return list(csv.DictReader(stream))


def field(rows, name):
    return np.array([float(r[name]) for r in rows])


def model(t, p):
    period, e, tp, gamma, amp, w = p[:6]
    drift = p[6] if len(p) > 6 else 0.0
    m = 2 * np.pi * ((np.asarray(t) - tp) / period % 1)
    E = m.copy()
    for _ in range(14):
        E -= (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    f = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    omega = np.deg2rad(w)
    return gamma + drift * (t - 56800) / 100 + amp * (np.cos(f + omega) + e * np.cos(omega))


def mass_function(p):
    return 86400 * p[0] * (p[4] * 1000) ** 3 * (1 - p[1] ** 2) ** 1.5 / (2 * np.pi * GM_SUN)


def fit(t, y, trend=True, loss="linear"):
    x0 = [19.08, 0.4, 56794, -30, 27, 280, -1.5]
    lo = [18.5, 0.0, 56784.0, -200.0, 0.0, -360.0, -50]
    hi = [19.6, 0.95, 56804.0, 200.0, 200.0, 720.0, 50]
    n = 7 if trend else 6
    r = least_squares(
        lambda p: model(t, p) - y,
        x0[:n],
        bounds=(lo[:n], hi[:n]),
        x_scale="jac",
        loss=loss,
        ftol=1e-12,
        xtol=1e-12,
    )
    if not r.success:
        raise RuntimeError(r.message)
    return r.x, r.fun


def rms(x):
    return np.sqrt(np.mean(np.square(x)))


def scan(t, y):
    """Two harmonics, constant and drift fitted at every trial frequency.
    This is an alias diagnostic. It does not compute a false-alarm probability.
    """
    tt = t - 56800
    step = 1.0 / (np.ptp(t) * 60)
    freq = np.arange(0.002, 5.0 + step / 2, step)
    scores = []
    for group in np.array_split(freq, int(np.ceil(len(freq) / 1500))):
        x = group[:, None] * tt * 2 * np.pi
        z = np.stack(
            [
                np.ones_like(x),
                np.broadcast_to(tt / 100, x.shape),
                np.cos(x),
                np.sin(x),
                np.cos(2 * x),
                np.sin(2 * x),
            ],
            axis=2,
        )
        q = np.linalg.qr(z, mode="reduced")[0]
        proj = np.einsum("ijk,j->ik", q, y)
        scores.extend(np.sqrt(np.clip((y @ y - (proj**2).sum(1)) / len(t), 0, None)))
    scores = np.asarray(scores)
    minima = find_peaks(-scores, distance=35)[0]
    print("Harmonic search, 0.2 to 500 days. Peaks by RMS, km/s")
    for j in minima[np.argsort(scores[minima])[:6]]:
        print(f"{1/freq[j]:12.6f} d  {scores[j]:7.3f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--recovered", type=Path)
    opt = parser.parse_args()
    rows = read(HERE / "velocities.csv")
    t = field(rows, "HJD_UTC_minus_2400000p5")
    y = field(rows, "extra_star_kms")
    if opt.recovered:
        inp = read(opt.recovered)
        if [r["id"] for r in inp] != [r["id"] for r in rows]:
            raise ValueError("Exposure order mismatch")
        y = field(inp, "peak_kms")
    n = len(y)
    assert n == 26 and np.all(np.diff(t) > 0)
    if opt.scan:
        scan(t, y)
    p, e = fit(t, y)
    stats = np.r_[p, mass_function(p)]
    l = []
    for i in range(n):
        k = np.arange(n) != i
        q, _ = fit(t[k], y[k])
        l.append(np.r_[q, mass_function(q)])
    se = np.std(l, axis=0) * np.sqrt(n - 1)
    print("Unweighted fit. Internal SE from leaving out each date in turn.")
    for key, v, s in zip(KEYS, stats, se):
        print(f"{key:34s} {v:14.6f} +/- {s:.6f}")
    print(f"RMS {rms(e):.4f} km/s, without drift {rms(fit(t,y,False)[1]):.4f} km/s")
    print(
        f"Conditional minimum mass for M_visible = 1.2 solar masses: "
        f"{brentq(lambda m:m**3/(1.2+m)**2-stats[-1],0,10):.3f} solar masses"
    )
    if opt.recovered:
        delta = y - field(rows, "extra_star_kms")
        print("Recovered vs archived velocities: median |difference|, maximum, N within 3 km/s")
        print(np.median(abs(delta)), max(abs(delta)), sum(abs(delta) < 3))
    else:
        for key in ["raw_red_kms", "raw_blue_kms", "other_red_kms"]:
            v = field(rows, key)
            fitv, res = fit(t, v, loss="soft_l1")
            print(
                f"{key} vs main series: median |diff| {np.median(abs(v-y)):.3f}, "
                f"N within 3 km/s {sum(abs(v-y)<3)}/26, "
                f"robust period {fitv[0]:.5f} d, full RMS {rms(res):.3f} km/s"
            )
        assert abs(p[0] - 19.07352) < 0.0002 and 0.35 < rms(e) < 0.37
        assert np.max(abs(model(t, p) - field(rows, "fitted_kms"))) < 0.001


if __name__ == "__main__":
    main()
