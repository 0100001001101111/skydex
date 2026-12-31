#!/usr/bin/env python3
"""Measure the glows of catalog.csv again in every separate public LoTSS DR3 observation that covers them.

    python3 remeasure.py [NAME ...]     e.g. python3 remeasure.py J1314+7015

Needs numpy, scipy, astropy and requests. Reads up to about 30 MB for each observation with HTTP ranges.
Compact sources are masked. The error is the scatter of the same circle at up to 200 random places.
Rule fixed before the first run: an observation shows the glow if it is above 3 sigma and at most 2 % of
the random circles reach it. A glow is listed only if at least two observations show it.
"""
import csv
import io
import sys
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd

HERE = Path(__file__).parent
TAP = "https://vo.astron.nl/tap/sync"
URL = "https://lofar-surveys.org/public/DR3/fields/{}/image_full_low_m.int.restored.fits"


def pointings(ra, dec):
    q = ("SELECT pointing_id,datefirstobs FROM lotss_dr3.pointings WHERE 1=CONTAINS(POINT('ICRS',"
         f"centeralpha,centerdelta),CIRCLE('ICRS',{ra},{dec},2.4))")
    t = requests.get(TAP, params=dict(LANG="ADQL", FORMAT="csv", QUERY=q), timeout=90).text
    return sorted(csv.DictReader(io.StringIO(t)), key=lambda p: float(p["datefirstobs"]))


def cut(name, ra, dec, half):
    url = URL.format(name)
    r = requests.get(url, headers={"Range": "bytes=0-28799"}, timeout=60)
    if r.status_code != 206:
        return None
    end = r.content.find(b"END" + b" " * 77) + 80
    h = fits.Header.fromstring(r.content[:end].decode("ascii"))
    start, px, n1, n2 = (end + 2879) // 2880 * 2880, abs(h["CDELT2"]) * 3600, h["NAXIS1"], h["NAXIS2"]
    x, y = (float(v) for v in WCS(h).celestial.all_world2pix(ra, dec, 0))
    k = int(half / px)
    y0, y1, x0, x1 = max(int(y) - k, 0), min(int(y) + k, n2), max(int(x) - k, 0), min(int(x) + k, n1)
    if y1 - y0 < k or x1 - x0 < k:
        return None
    r = requests.get(url, headers={"Range": f"bytes={start + y0 * n1 * 4}-{start + y1 * n1 * 4 - 1}"}, timeout=300)
    if r.status_code != 206:
        return None
    return np.frombuffer(r.content, ">f4").reshape(-1, n1)[:, x0:x1].astype(float), x - x0, y - y0, px, h["BMAJ"] * 3600


def measure(a, cx, cy, px, beam, R, rng):
    ok = np.isfinite(a)
    a = np.where(ok, a, 0)
    if not ok[int(cy) - 3:int(cy) + 4, int(cx) - 3:int(cx) + 4].all():
        return None
    rms = 1.48 * np.median(abs(a[ok] - np.median(a[ok])))
    bad = nd.binary_dilation(a - nd.gaussian_filter(a, 1.6 * beam / px) > 6 * rms, iterations=3) | ~ok
    Y, X = np.mgrid[:a.shape[0], :a.shape[1]]
    area = 1.133 * (beam / px) ** 2

    def flux(x, y):
        q = np.hypot(X - x, Y - y) * px
        i, o, n = (q < R) & ~bad, (q > 1.5 * R) & (q < 2.4 * R) & ~bad, (q < R).sum()
        return (a[i].mean() - np.median(a[o])) * n / area * 1e3 if i.sum() > .5 * n and o.sum() > 40 else np.nan

    v, copies, edge = flux(cx, cy), [], 1.5 * R / px
    for _ in range(1200):
        x, y = rng.uniform(edge, a.shape[1] - edge), rng.uniform(edge, a.shape[0] - edge)
        if np.hypot(x - cx, y - cy) * px > 3 * R:
            copies.append(flux(x, y))
        if len(copies) == 200:
            break
    c = np.array([q for q in copies if np.isfinite(q)])
    if len(c) < 41 or not np.isfinite(v):
        return None
    err = 1.48 * np.median(abs(c - np.median(c)))
    return v, err, (v - np.median(c)) / err, float(np.mean(c >= v))


def main():
    for r in csv.DictReader(open(HERE / "catalog.csv")):
        if len(sys.argv) > 1 and r["name"].split()[1] not in sys.argv[1:]:
            continue
        ra, dec, R, rng, seen = float(r["ra_deg"]), float(r["dec_deg"]), float(r["circle_arcsec"]), np.random.default_rng(7), 0
        for p in pointings(ra, dec):
            c = cut(p["pointing_id"], ra, dec, max(1620, 5.5 * R))
            m = c and measure(*c, R, rng)
            if m:
                shown = m[2] > 3 and m[3] <= .02
                seen += shown
                print(f"{r['name']} {p['pointing_id']:12s} {m[0]:6.1f} +/- {m[1]:.1f} mJy, {m[2]:.1f} sigma, random circles {m[3]:.1%}{'' if shown else '  NOT SHOWN'}", flush=True)
        print(f"{r['name']}: shown in {seen} observations")


if __name__ == "__main__":
    main()
