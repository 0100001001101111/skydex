#!/usr/bin/env python3
"""Fetch the three public LoTSS DR3 single-pointing images that cover the ring and repeat its measurement.

    python3 remeasure.py            (needs numpy, scipy, astropy, requests; reads about 60 MB)

Writes observations.csv and profile.csv. The ellipse was fixed on the combined map before the single
observations were opened: centre 229.2550 +48.7167, semi-major axis 102 arcsec, axis ratio 0.7.
"""
import csv
import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd

RA, DEC, A, Q, ANGLE = 229.2550, 48.7167, 102.0, 0.7, 135.0
POINTINGS = [("P227+50", "2015-02-24", "261311"), ("P229+48", "2015-10-28", "402203"), ("P231+50", "2016-03-03", "433024")]
URL = "https://lofar-surveys.org/public/DR3/fields/{}/image_full_low_m.int.restored.fits"
HALF, STEPS, NCOPY = 1620.0, np.arange(0, 2.21, 0.2), 400


def rows(url):
    """Header and the band of rows around the ring, read with HTTP ranges."""
    head = requests.get(url, headers={"Range": "bytes=0-28799"}, timeout=60).content
    end = head.find(b"END" + b" " * 77) + 80
    h = fits.Header.fromstring(head[:end].decode("ascii"))
    start, wcs, px = (end + 2879) // 2880 * 2880, WCS(h).celestial, abs(h["CDELT2"]) * 3600
    x, y = (float(v) for v in wcs.all_world2pix(RA, DEC, 0))
    k, n = int(HALF / px), h["NAXIS1"]
    y0, y1, x0 = int(y) - k, int(y) + k, int(x) - k
    r = requests.get(url, headers={"Range": f"bytes={start + y0 * n * 4}-{start + y1 * n * 4 - 1}"}, timeout=300)
    assert r.status_code == 206, "the server did not send the requested rows"
    return np.frombuffer(r.content, ">f4").reshape(-1, n)[:, x0:x0 + 2 * k].astype(float), x - x0, y - y0, px, h["BMAJ"] * 3600


def main():
    rng, obs, prof = np.random.default_rng(1517), [], {round(float(s) + 0.1, 1): {} for s in STEPS[:-1]}
    for name, date, obsid in POINTINGS:
        a, cx, cy, px, beam = rows(URL.format(name))
        rms = 1.48 * np.median(abs(a - np.median(a)))
        mask = nd.binary_dilation(a - nd.gaussian_filter(a, 1.6 * beam / px) > 6 * rms, iterations=3)
        Y, X = np.mgrid[:a.shape[0], :a.shape[1]]
        t = np.radians(ANGLE)

        def radius(x, y):
            u, v = (X - x) * px, (Y - y) * px
            return np.hypot(u * np.cos(t) + v * np.sin(t), (-u * np.sin(t) + v * np.cos(t)) / Q) / A

        def mean(e, lo, hi):
            k = (e >= lo) & (e < hi) & ~mask
            return a[k].mean() * 1e6 if k.sum() > 12 else np.nan

        def contrast(x, y):
            e = radius(x, y)
            return mean(e, .84, 1.16) - mean(e, 0, .55)

        e = radius(cx, cy)
        sky = np.median(a[(e > 2.4) & (e < 3.4) & ~mask]) * 1e6
        copies = np.array([contrast(*rng.uniform(80, len(a) - 80, 2)) for _ in range(NCOPY)])
        copies = copies[np.isfinite(copies)]
        c, err = contrast(cx, cy), 1.48 * np.median(abs(copies - np.median(copies)))
        blank = lambda lo, hi: np.nanstd([mean(radius(*rng.uniform(260, len(a) - 260, 2)), lo, hi) - sky for _ in range(60)])
        obs.append(dict(pointing=name, date=date, obsid=obsid, rms_uJy_beam=round(rms * 1e6), centre=round(mean(e, 0, .55) - sky), rim=round(mean(e, .84, 1.16) - sky), rim_minus_centre=round(c), scatter=round(err), copies_reaching=int((copies >= c).sum()), copies=len(copies)))
        for lo in STEPS[:-1]:
            prof[round(float(lo) + 0.1, 1)][name] = (round(mean(e, lo, lo + .2) - sky), round(blank(lo, lo + .2)))
        print(obs[-1], flush=True)
    with open("observations.csv", "w", newline="") as f:
        w = csv.DictWriter(f, obs[0]); w.writeheader(); w.writerows(obs)
    with open("profile.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["radius_in_rim_radii", "feb_2015", "oct_2015", "mar_2016", "err_feb_2015", "err_oct_2015", "err_mar_2016"])
        for r, d in prof.items():
            w.writerow([r] + [d[p[0]][0] for p in POINTINGS] + [d[p[0]][1] for p in POINTINGS])


if __name__ == "__main__":
    main()
