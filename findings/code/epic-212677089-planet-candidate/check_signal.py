"""Recover the 19.46-day transit signal of EPIC 212677089 from public K2 light curves of Campaigns 6 and 17.

Downloads the EVEREST v2 and K2SFF light curves from MAST, removes slow trends with a running median that ignores the
signal, runs a box least squares (BLS) search on each campaign by itself and on its inverted copy, and measures each dip.
Needs numpy and astropy. Run: python check_signal.py
Writes folded_light_curve.csv and transit_depths.csv next to this script.
"""
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.timeseries import BoxLeastSquares

EPIC, CAMPAIGNS = "212677089", ("06", "17")
P, T0, DUR = 19.45718, 2458187.2213 - 2454833, 5.16 / 24  # period, mid-transit (BJD - 2454833), duration; days
BASE = "https://archive.stsci.edu/missions/hlsp"
HERE = Path(__file__).resolve().parent


def load(url, columns, extension):
    path = HERE / url.rsplit("/", 1)[1]
    if not path.exists():
        for attempt in range(6):  # the archive sometimes answers 503
            try:
                path.write_bytes(urllib.request.urlopen(url, timeout=120).read())
                break
            except urllib.error.HTTPError as err:
                if err.code != 503 or attempt == 5:
                    raise
                time.sleep(10)
    with fits.open(path) as h:
        return [np.array(h[extension].data[c], dtype=float) for c in columns]


def curves(c):
    d = f"c{c}/{EPIC[:4]}00000/{EPIC[4:]}"
    te, fe, q = load(f"{BASE}/everest/v2/{d}/hlsp_everest_k2_llc_{EPIC}-c{c}_kepler_v2.0_lc.fits", ("TIME", "FLUX", "QUALITY"), 1)
    ts, fs = load(f"{BASE}/k2sff/{d}/hlsp_k2sff_k2_lightcurve_{EPIC}-c{c}_kepler_v1_llc.fits", ("T", "FCOR"), "BESTAPER")
    ok = np.isfinite(te) & np.isfinite(fe) & ((q.astype(np.int64) & (2**23 - 1)) == 0)
    return {"EVEREST": (te[ok], fe[ok]), "K2SFF": (ts[np.isfinite(fs)], fs[np.isfinite(fs)])}


def phase(t):
    return (t - T0 + P / 2) % P - P / 2


def noise(y):
    return 1.4826 * np.median(np.abs(y - np.median(y)))


def flatten(t, f, mask=True, half_window=1.0):
    """Divide by a 2-day running median (transits left out when mask is True), then drop outliers."""
    out = np.abs(phase(t)) > DUR / 2 + 0.03 if mask else np.ones(len(t), bool)
    med = np.array([np.median(f[out][np.abs(t[out] - x) < half_window]) for x in t])
    y = f / med - 1
    keep = np.abs(y) < 5 * noise(y)
    return t[keep], y[keep]


def bls(t, y):
    periods = np.exp(np.arange(np.log(1), np.log(30), 0.25 * 3.5 / 24 / np.ptp(t)))
    r = BoxLeastSquares(t, y, np.full(len(t), noise(y))).power(periods, [2.5 / 24, 3.5 / 24, 5 / 24], objective="snr")
    i = int(np.nanargmax(r.depth_snr))
    return r.period[i], r.depth_snr[i], r.transit_time[i], r


def depths(t, y):
    rows, s = [], noise(y)
    for n in range(-60, 60):
        d = t - (T0 + n * P)
        i, o = np.abs(d) < DUR / 2 - 0.01, (np.abs(d) > DUR / 2 + 0.03) & (np.abs(d) < 0.6)
        if i.sum() >= 4 and o.sum() >= 10:
            rows.append((T0 + n * P + 2454833, 1e6 * (y[o].mean() - y[i].mean()), 1e6 * s * np.sqrt(1 / i.sum() + 1 / o.sum()), i.sum(), n))
    return np.array(rows)


def mean(d, e):
    w = 1 / e**2
    return (w * d).sum() / w.sum(), w.sum() ** -0.5


if __name__ == "__main__":
    lines, fold = [], []
    pooled = {"EVEREST": [], "K2SFF": []}
    for c in CAMPAIGNS:
        for name, (t, f) in curves(c).items():
            tu, yu = flatten(t, f, mask=False)
            for y, lab in ((yu, "blind"), (-yu, "inverted (control)")):
                p, sn, tc, _ = bls(tu, y)
                n = np.round((tc - T0) / P)
                print(f"C{int(c)} {name}, {lab}: strongest period {p:.3f} d, S/N {sn:.1f}, offset from the ephemeris {24 * (tc - T0 - n * P):+.1f} h")
            tm, ym = flatten(t, f)
            dd = depths(tm, ym)
            pooled[name].append(dd)
            sec = np.abs(np.abs(phase(tm)) - P / 2) < DUR / 2
            print(f"   mean depth %.0f +- %.0f ppm" % mean(dd[:, 1], dd[:, 2]), f"({len(dd)} transits); phase 0.5 depth {-1e6 * ym[sec].mean():.0f} +- {1e6 * noise(ym) / np.sqrt(sec.sum()):.0f} ppm; scatter {1e6 * noise(ym):.0f} ppm")
            for r in dd:
                lines.append(f"C{int(c)},{name},{r[0]:.4f},{r[1]:.1f},{r[2]:.1f},{int(r[3])}")
            if name == "EVEREST":
                fold.append((24 * phase(tm), ym, noise(ym), int(c)))
    for name, parts in pooled.items():
        dd = np.vstack(parts)
        odd = dd[:, 4].astype(int) % 2 == 1
        print(f"{name}, both campaigns: mean %.0f +- %.0f" % mean(dd[:, 1], dd[:, 2]), "ppm; odd %.0f +- %.0f" % mean(dd[odd, 1], dd[odd, 2]), "; even %.0f +- %.0f ppm" % mean(dd[~odd, 1], dd[~odd, 2]), f"; {len(dd)} transits, chi2 of a constant depth {(((dd[:, 1] - mean(dd[:, 1], dd[:, 2])[0]) / dd[:, 2]) ** 2).sum():.1f}")
    rows = []
    for x, y, s, c in fold:
        for b in np.arange(-12, 12, 0.5):
            k = (x >= b) & (x < b + 0.5)
            if k.sum() > 1:
                rows.append(f"C{c},{b + 0.25:.2f},{1e6 * y[k].mean():.1f},{1e6 * s / np.sqrt(k.sum()):.1f}")
    (HERE / "transit_depths.csv").write_text("campaign,light_curve,mid_transit_bjd,depth_ppm,error_ppm,points_in_transit\n" + "\n".join(lines) + "\n")
    (HERE / "folded_light_curve.csv").write_text("campaign,hours_from_mid_transit,flux_change_ppm,error_ppm\n" + "\n".join(rows) + "\n")
