"""Reproduce the 18 July 1999 CFHT moving-source test with the supplied sky tracks.

python cfht1999.py DIRECTORY       # working/cache directory for four CADC HDUs
Requires numpy, scipy and astropy. No orbit adjustment or image-peak alignment.
"""
import csv
import hashlib
import itertools
from pathlib import Path
import sys
from urllib.request import urlopen

import numpy as np
from astropy.io import fits
from scipy import ndimage as nd
from scipy.fft import rfft2, irfft2
from scipy.signal.windows import tukey

ROOT = Path(__file__).resolve().parent
SCALE = 0.2
HALF = 144
N = 2 * HALF
yy, xx = np.mgrid[-HALF:HALF, -HALF:HALF]
GRID = SCALE * np.stack([xx, yy], axis=-1)
FX = np.fft.rfftfreq(N, SCALE)[None, :]
FY = np.fft.fftfreq(N, SCALE)[:, None]
WINDOW = np.outer(tukey(N, 0.3), tukey(N, 0.3))


def records(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def scatter(a):
    return 1.4826 * np.nanmedian(abs(a - np.nanmedian(a)))


def detector(row, cache):
    path = cache / (row["obs"] + "_11.fits")
    if not path.exists():
        with urlopen(row["url"], timeout=100) as response:
            data = response.read(24000000)
        if not data.startswith(b"SIMPLE"):
            raise ValueError("Expected a FITS extension from CADC")
        path.write_bytes(data)
    with fits.open(path, memmap=False) as hd:
        image = hd[-1].data.astype("<f4")
        h = hd[-1].header
        assert int(h["IMAGEID"]) == 5 and float(h["EXPTIME"]) == 480
        assert abs(float(h["MJD-OBS"]) + 240 / 86400 - float(row["mjd"])) < 1e-6
        # CADC's creation timestamp changes. Compare pixel contents.
        assert hashlib.sha256(image.tobytes()).hexdigest() == row["sha256_pixels"]
        bad = image >= 0.96 * float(h.get("SATURATE", 65000))
    assert image.shape == (4128, 2080)
    bias = nd.median_filter(np.nanmedian(image[1:, 2049:], axis=1), size=15)
    image -= np.r_[bias[0], bias][:, None]
    image[bad] = np.nan
    image[:4] = image[4100:] = np.nan
    image[:, :5] = image[:, 2049:] = np.nan
    cols = np.full(image.shape[1], np.nan, dtype=np.float32)
    cols[5:2049] = np.nanmedian(image[::11, 5:2049], axis=0)
    baseline = nd.median_filter(np.nan_to_num(cols, nan=np.nanmedian(image[::9, ::9])), 21)
    image[:, abs(cols - baseline) > .8 * scatter(image[::9, ::9])] = np.nan
    return image


def cutout(row, image):
    x, y = (int(float(row[k])) for k in ["x", "y"])
    return image[y-135:y+136, x-135:x+136]


def sample(image, xy, order=1):
    return nd.map_coordinates(image, np.moveaxis(xy[..., ::-1], -1, 0),
                              order=order, mode="constant", cval=0.0)


def prepare(cache, tile=None, images=None):
    rows = records("cf_frames.csv")
    if tile is not None:
        rows = [dict(r, **tile[r["obs"]]) for r in rows]
    stars = records("cf_psfs.csv")
    rd = np.array([[float(r["ra"]), float(r["dec"])] for r in rows])
    origin = rd.mean(axis=0)
    loc = (rd - origin) * [3600 * np.cos(np.deg2rad(origin[1])), 3600]
    frames, psfs, trails, clean = [], [], [], []
    for i, row in enumerate(rows):
        data = cutout(row, images[i] if images is not None else detector(row, cache))
        noise = scatter(data)
        u = (data - np.nanmedian(data)) / noise
        good = np.isfinite(u) & (u > -8) & (u < 18)
        bg = nd.gaussian_filter(np.where(good, u, 0), 8) / np.maximum(
            .3, nd.gaussian_filter(good.astype(float), 8))
        j = np.array([float(row[k]) for k in ["j11", "j12", "j21", "j22"]]).reshape(2, 2)
        centre = 135 + np.mod([float(row["x"]), float(row["y"])], 1)
        coords = centre + (GRID - loc[i]) @ j
        frames.append(sample(np.where(good, u - bg, 0), coords, 3) * WINDOW)
        clean.append(nd.gaussian_filter(sample(good.astype(float), coords), 2))
        # Median images of field stars in detector coordinates, including asymmetry.
        p = np.array([[float(r["p" + str(k)]) for k in range(33)] for r in stars
                      if r["obs"] == row["obs"]])
        assert p.shape == (33, 33)
        p = sample(p, 16 + GRID @ j, 3)
        weight = 10 ** (0.4 * (float(row["zp"]) - 27)) / noise
        psfs.append(np.fft.ifftshift(p) * weight / p.sum())
        trail = np.array([float(row["ve"]), float(row["vn"])]) * 480 / 3600
        trails.append(np.sinc(FX * trail[0] + FY * trail[1]))
    return rfft2(frames), rfft2(psfs), np.array(trails), np.array(clean), loc


def response(prepared, subset):
    y, p, tr, cover, loc = [a[list(subset)] for a in prepared]
    denom = np.sum(abs(p)**2, axis=0).clip(1e-18)
    stationary = np.sum(y * p.conj(), axis=0) / denom
    return irfft2((y - stationary * p) * p.conj() * tr), cover, loc


def test(prepared, shift, subset, offsets):
    res, cover, loc = response(prepared, subset)
    positions = loc + shift[list(subset)]
    xy = HALF + (positions[:, None] + offsets[None]) / SCALE
    mat = np.array([sample(r, xy) for r in res])
    k = np.arange(len(subset))
    score = mat[k, k].sum(axis=0)
    mask = np.array([sample(c, xy) for c in cover]).min(axis=(0, 1)) > .8
    on = bool(mask[0])
    valid = mask.copy()
    valid[0] = False
    s = score[valid]
    z = (score - np.median(s)) / scatter(s)
    zrev = (mat[k, k[::-1]].sum(axis=0) - np.median(s)) / scatter(s)
    own = (mat[k, k, None, :] >= mat - 1e-10).all(axis=(0, 1))
    orders = np.array(list(itertools.permutations(k)))
    sums = mat[k, orders, 0].sum(axis=1)
    return dict(z=z, valid=valid, on=on, own=own, reverse=zrev, matrix=mat[:, :, 0],
                rank=int(np.sum(sums >= sums[0] - 1e-10)), n_orders=len(orders),
                centre=np.median(s), scale=scatter(s), residual=res, positions=positions)


def shifts():
    table = records("cf_predictions.csv")
    return {label: np.array([[float(r["east"]), float(r["north"])] for r in table
                             if r["model"] == label])
            for label in dict.fromkeys(r["model"] for r in table)}


def nearby():
    # Compare only displaced paths. The test offsets are spaced by 1.6 arcseconds.
    y, x = np.mgrid[-10:11, -10:11]
    keep = (x*x+y*y >= 9) & (x*x+y*y <= 100)
    return np.vstack([[0., 0.], np.c_[x[keep], y[keep]] * 1.6])


def run(cache):
    cache.mkdir(exist_ok=True, parents=True)
    prepared = prepare(cache)
    offsets = nearby()
    full = tuple(range(4))
    splits = [full, (0, 1), (2, 3), (0, 2), (1, 3)] + list(itertools.combinations(full, 3))
    results = []
    for name, shift in shifts().items():
        for group in (splits if name == "skydex" else [full]):
            res = test(prepared, shift, group, offsets)
            assert res["on"]
            z, mask, own = res["z"], res["valid"], res["own"]
            hit = (z >= z[0]) & mask
            r = dict(model=name, frames="".join(str(j+1) for j in group),
                     score=round(z[0], 5), reversed=round(res["reverse"][0], 5),
                     rank=res["rank"], orders=res["n_orders"], correct=int(own[0]),
                     controls=int(mask.sum()), ge=int(sum(hit)), ge_correct=int(sum(hit & own)))
            results.append(r)
            print(name, r["frames"], r["score"], r["reversed"], r["rank"], r["correct"],
                  r["ge"], r["ge_correct"], r["controls"])
            if name == "skydex" and group == full:
                controls = [dict(east=round(x, 3), north=round(y, 3),
                                 score=round(z[k], 7), correct=int(own[k]),
                                 reversed=round(res["reverse"][k], 7))
                            for k, (x, y) in enumerate(offsets) if mask[k] or k == 0]
                write(cache / "cf_offsets.csv", controls)
                np.savetxt(cache / "cf_times.csv", res["matrix"], delimiter=",",
                           header="497266,497270,497274,497278", comments="")
    write(cache / "cf_scores.csv", results)


def field(cache):
    images = [detector(r, cache) for r in records("cf_frames.csv")]
    tiles = {}
    for t in records("cf_tiles.csv"):
        tiles.setdefault(t["tile"], {})[t["obs"]] = t
    baseline = shifts()["skydex"]
    result = []
    for name, tile in tiles.items():
        prepared = prepare(cache, tile, images)
        shift = np.zeros((4, 2)) if name == "Trinculo" else baseline
        out = test(prepared, shift, range(4), nearby())
        z, valid, ok = out["z"], out["valid"], out["own"]
        if name == "U1":
            threshold = z[0]
        if valid.sum() < 150:
            continue
        pos = valid & (z >= threshold)
        neg = valid & (z <= -threshold)
        result.append(dict(tile=name, valid=int(valid.sum()), high=int(pos.sum()),
                           high_correct=int(sum(pos & ok)), low=int(neg.sum()),
                           centre=round(z[0], 6) if out["on"] else "",
                           reversed=round(out["reverse"][0], 6) if out["on"] else "",
                           rank=out["rank"] if out["on"] else "",
                           own=int(ok[0]) if out["on"] else ""))
        if name in ("U1", "Trinculo"):
            print(result[-1])
        if len(result) % 20 == 0:
            print(len(result), "patches", flush=True)
    write(cache / "cf_field.csv", result)
    print({k: sum(r[k] for r in result if r["tile"] not in ("U1", "Trinculo"))
           for k in ("valid", "high", "high_correct", "low")})


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Supply a working directory for the four FITS downloads and results")
    run(Path(sys.argv[1]))
    field(Path(sys.argv[1]))
