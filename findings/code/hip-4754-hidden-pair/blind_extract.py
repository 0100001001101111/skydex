"""Recreate the order 52 and 51 arrays used to measure the shuffled visits.

Downloads 80 KOA FITS frames and four PHOENIX files, checking the byte hashes.
Only the small extracted arrays are written to the output directory.
"""

import argparse
import csv
import hashlib
import io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import requests
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d as gf, median_filter, percentile_filter

ROOT = Path(__file__).resolve().parent
KOA = "https://koa.ipac.caltech.edu/cgi-bin/getKOA/nph-getKOA?return_mode=json&filehand="
PH = "https://phoenix.astro.physik.uni-goettingen.de/data/v1.0/HiResFITS/"
GRID = "PHOENIX-ACES-AGSS-COND-2011"
MODELS = [
    ("5900_4.5_-1.5_0.4", "087d9b89e0ac355fce713245b67b633bb1e20a1c632495fe4be6e5d55a5eda73"),
    ("3800_5.0_-1.5_0.4", "909818ec4d6311378d29293e16f47a0dedd18a62316f0c95e8369373f418ba35"),
    ("5800_4.5_-1.0_0.0", "18ebc16ca475673108d785cc13f869dc615d8ce32b1785a8b685d290d7d1bac0"),
]


def fetch(url, sha):
    for attempt in range(3):
        try:
            with requests.get(url, timeout=(15, 100)) as response:
                response.raise_for_status()
                raw = response.content
            break
        except requests.RequestException:
            if attempt == 2:
                raise
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError(f"Unexpected checksum for {url}")
    return fits.getdata(io.BytesIO(raw), memmap=False)


def templates(out):
    wave = fetch(
        PH + "WAVE_" + GRID + ".fits",
        "9befb317a6d37bf8cf031e9ef1ba8a942f2f13786c953348f437aaffadf60f73",
    )
    use = (wave >= 14500) & (wave <= 15150)
    for name, digest in MODELS:
        t, g, z, a = map(float, name.split("_"))
        suffix = f".Alpha={a:+.2f}" if a else ""
        metal = f"{z:+.1f}" + suffix
        url = PH + f"{GRID}/Z{metal}/lte{int(t):05d}-{g:.2f}{metal}.{GRID}-HiRes.fits"
        flux = fetch(url, digest)
        np.savez_compressed(out / (name + ".npz"), wave=wave[use], F=flux[use])
        print("template", name, flush=True)


x = np.arange(1024)
pos = np.array([9, 108, 211, 318, 429, 545, 665, 791, 923])


def findorder(z):
    col = np.median(z[:, 448:580], axis=1)
    shift = np.arange(-33, 89)
    cc = np.array([np.sum(np.maximum(col[np.clip(pos[1:] + s, 0, 1023)], 0)) for s in shift])
    off = shift[cc.argmax()]
    ctr = np.clip(pos + off, 0, 1023)
    anchors = []
    for k in ctr:
        y = np.arange(max(0, k - 12), min(1024, k + 13))
        anchors.append(y[col[y].argmax()])
    return np.array(anchors), col


def trace(z, anchor):
    cx = np.arange(24, 1010, 36)
    est = []
    for k in cx:
        y = np.arange(max(0, anchor - 20), min(anchor + 22, 1024))
        cut = np.median(z[y, k - 18 : k + 18], axis=1)
        peak = y[cut.argmax()]
        base = np.median(cut)
        w = (cut - base).clip(0) * (abs(y - peak) < 6)
        est.append(w @ y / max(w.sum(), 0.1))
    yy = np.asarray(est)
    v = np.ones(len(cx), bool)
    for _ in range(3):
        poly = np.polyfit(cx[v] - 512, yy[v], 3)
        dy = yy - np.polyval(poly, cx - 512)
        v = abs(dy) < max(0.4, 3.8 * np.median(abs(dy)))
        if v.sum() <= 8:
            break
    return np.polyval(poly, x - 512), np.median(abs(dy))


def extract(z, F, seed):
    y, trerr = trace(z, seed)
    q = np.rint(y).astype(int)[None, :] + np.arange(-6, 7)[:, None]
    ii = q.clip(0, 1023)
    dy = q - y
    a = z[ii, x]
    flat = F[ii, x]
    fmed = median_filter(flat, (3, 5))
    bad = (flat < 200) | (flat < 0.65 * fmed) | (flat > 1.45 * fmed) | (ii != q)
    w = np.exp(-0.5 * (dy / 2.3) ** 2)
    r = a / np.maximum(flat, 600.0)
    # Reject pixel responses inconsistent with the local spatial distribution.
    # Sum tapered weights and compensate only for missing aperture pixels.
    mod = median_filter(r, (1, 5))
    limit = 0.35 * np.maximum(abs(mod), np.maximum(0.002, 0.25 * np.median(np.max(mod, axis=0))))
    bad |= abs(r - mod) > np.maximum(limit, 8.0 * np.median(abs(r - mod)))
    weight = w * (~bad)
    r = (weight * r).sum(axis=0) / np.maximum(0.08, (weight * w).sum(axis=0))
    frac = (weight * w).sum(axis=0) / (w * w).sum(axis=0)
    # Upper envelope on scales much wider than photospheric lines, preserving water tellurics.
    cont = gf(percentile_filter(r, 85, size=37), 21)
    ok = (frac > 0.72) & (y > 4) & (y < 1019) & (cont > 0.08 * np.median(cont[150:870]))
    flux = r / np.maximum(0.001, cont)
    return flux, ok, np.array([seed, trerr, y[512], np.std(y), np.median(cont), ok.mean()])


def image(row):
    return fetch(KOA + row["filehand"], row["sha256"]).astype(float)


def frames(out):
    with (ROOT / "blind_frames.csv").open() as f:
        rows = list(csv.DictReader(f))
    if len({r["koaid"] for r in rows}) != 80:
        raise ValueError("incomplete frame list")
    for dt in sorted({r["koaid"][3:11] for r in rows}):
        day = [r for r in rows if r["koaid"][3:11] == dt]

        def stack(name):
            chosen = [r for r in day if r["use"] == name]
            with ThreadPoolExecutor(3) as pool:
                return np.stack(list(pool.map(image, chosen)))

        flat = np.median(stack("flats" + dt), axis=0) - np.median(stack("darks" + dt), axis=0)
        for tag in sorted({r["use"] for r in day if r["use"].startswith(("star", "A0"))}):
            z = stack(tag)
            flux = []
            valid = []
            for j in range(len(z)):
                # Alternate slit positions. Adjacent exposures share sky subtraction.
                diff = z[j] - z[j ^ 1]
                posj, _ = findorder(diff)
                f, m, _ = zip(*(extract(diff, flat, int(y)) for y in posj[1:3]))
                flux.append(f)
                valid.append(m)
            np.savez_compressed(
                out / (tag + ".npz"), flux=np.array(flux, dtype=np.float32), valid=np.array(valid)
            )
            print(tag, dt, len(z), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("hip4754-orders"))
    parser.add_argument("--only", choices=("frames", "templates"))
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    if args.only != "frames":
        templates(args.out)
    if args.only != "templates":
        frames(args.out)
