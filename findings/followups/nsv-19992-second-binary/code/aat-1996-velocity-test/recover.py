"""Look for a third spectrum in NSV 19992, starting with public UVES fluxes.

This is a compact cross-check, implemented separately from the code that made
velocities.csv. It reads no prior third-light velocity, period, or expected
output. Approximate starting velocities of the two known A stars are supplied.
Run 'python recover.py --cache uves --fetch' once, then omit --fetch.
Use --output to choose a new CSV. About 102 MB of public archive downloads.
"""

import argparse
import csv
import hashlib
from pathlib import Path
import re
from urllib.request import urlopen
import numpy as np
from astropy.io import fits
from scipy.fft import rfft, irfft, rfftfreq
from scipy.ndimage import gaussian_filter1d as smooth
from scipy.signal.windows import tukey

HERE = Path(__file__).resolve().parent
C, DV = 299792.458, 1.5
PROCYON = -1.717752425  # measured heliocentric velocity in ref133
BANDS = [
    (4910, 5020),
    (5022, 5130),
    (5132, 5240),
    (5242, 5352),
    (5354, 5466),
    (5468, 5576),
    (5580, 5670),
    (5985, 6090),
    (6092, 6200),
    (6395, 6495),
    (6630, 6735),
]


def read_one(row, cache, fetch):
    name = row["id"]
    if not re.fullmatch("r[0-9]{2}|ref133", name):
        raise ValueError(name)
    path = cache / (name + ".fits")
    size = int(row["bytes"])
    if not 1000000 < size < 8000000:
        raise ValueError(size)
    if path.exists():
        data = path.read_bytes()
    elif fetch:
        url = row["url"]
        if not re.fullmatch(r"https://dataportal\.eso\.org/dataPortal/file/ADP\.[0-9T:.-]+", url):
            raise ValueError(url)
        print("Getting", row["id"], flush=True)
        with urlopen(url, timeout=100) as response:
            data = response.read(size + 1)
    else:
        raise FileNotFoundError(f"{path} is missing. Specify --fetch to retrieve it.")
    if len(data) != size or hashlib.sha256(data).hexdigest() != row["sha256"]:
        raise ValueError(f"Check version or integrity of {name}")
    if not path.exists():
        with path.open("xb") as f:
            f.write(data)
    with fits.open(path, memmap=False) as ff:
        h = ff[0].header
        assert h["SPECSYS"] == "TOPOCENT"
        if name != "ref133":
            assert h["PROG_ID"].startswith("593.D-0037") and h["NCOMBINE"] == 1
            assert h["PROV1"] == row["detector_ID"]
        wave, flux, err = (
            np.array(ff[1].data[k][0], float) for k in ("WAVE", "FLUX_REDUCED", "ERR_REDUCED")
        )
    correction = float(row["heliocor_kms"]) - (PROCYON if name == "ref133" else 0)
    return wave * (1 + correction / C), flux, err


def hp(grid, raw):
    """High-pass each spectrum with a 70 km/s Gaussian baseline."""
    wave, flux, err = raw
    y, e = (np.interp(grid, wave, x) for x in (flux, err))
    ok = np.isfinite(y) & (y > 0) & np.isfinite(e) & (e > 0)
    if ok.mean() < 0.9:
        raise ValueError("Insufficient coverage")
    n = round(360 / DV)
    xs, ys = [], []
    for a in range(0, len(y), n):
        f = y[a : a + n][ok[a : a + n]]
        if f.size:
            xs.append(a + (n - 1) / 2)
            ys.append(np.percentile(f, 90))
    i = np.arange(len(y))
    cont = smooth(np.interp(i, xs, ys), n / 2)
    s = y / cont
    ok &= s < 1.17
    s = np.interp(i, i[ok], s[ok])
    return smooth(s, 70 / DV) - s, np.nanmedian(e[ok] / cont[ok])


class Band:
    def __init__(self, lo, hi, raw, ref):
        x = lo * np.exp(np.arange(0, C * np.log(hi / lo), DV) / C)
        self.n = len(x)
        window = tukey(self.n, min(1.0, 760 / (self.n * DV)))
        y, err = zip(*(hp(x, r) for r in raw))
        self.w = 1 / np.asarray(err)
        self.spec = rfft(np.asarray(y) * window, axis=1).T * self.w
        self.freq = 2 * np.pi * rfftfreq(self.n, DV)
        self.ref = rfft(hp(x, ref)[0] * window)

    def design(self, v, a, region):
        k = self.freq[region, None, None]
        # Unknown common rest spectra for two hot stars and the telluric frame.
        return np.exp(-1j * k * v) * a * self.w[:, None]

    def step(self, v, a):
        take = (self.freq > 0.035) & (self.freq < 0.85)
        d = self.design(v, a, take)
        f = self.spec[take]
        coef = (np.linalg.pinv(d, rcond=0.0001) @ f[:, :, None])[:, :, 0]
        components = d * coef[:, None, :]
        residual = f - components.sum(axis=2)
        hot = components[:, :, :2]
        k = self.freq[take, None, None]
        slope = -1j * k * hot * np.exp(-0.5 * (k * np.array([3.2, 1.3])) ** 2)
        basis = np.concatenate([slope, hot], axis=2)
        g = np.einsum("fna,fnb->nab", basis.conj(), basis).real
        b = np.einsum("fna,fn->na", basis.conj(), residual).real
        return g / self.n, b / self.n

    def ccf(self, v, a, ix):
        d = self.design(v, a, slice(None))
        q = np.linalg.qr(d, mode="reduced")[0]
        weights = np.einsum("fnr,fn->fr", q.conj(), self.spec)
        residual = self.spec - np.einsum("fnr,fr->fn", q, weights)
        residual[0] = 0
        z = irfft((residual * self.ref[:, None].conj()).T, n=self.n)
        return z[:, ix % self.n] * self.w[:, None]


def extract(rows, cache, fetch):
    raw = [read_one(r, cache, fetch) for r in rows]
    assert len(raw) == 27 and rows[-1]["id"] == "ref133"
    ref = raw.pop()
    bands = [Band(lo, hi, raw, ref) for lo, hi in BANDS]
    cols = ("A_start_kms", "B_start_kms", "heliocor_kms")
    v = np.array([[float(r[c]) for c in cols] for r in rows[:-1]])
    a = np.ones_like(v)
    # Fit the hot pair alone. The observer frame stays fixed.
    for _ in range(8):
        g, b = [np.sum(arr, axis=0) for arr in zip(*(s.step(v, a) for s in bands))]
        delta = np.linalg.solve(g, b[:, :, None])[:, :, 0]
        v[:, :2] += np.clip(delta[:, :2], -1, 1)
        a[:, :2] *= 1 + np.clip(delta[:, 2:], -0.04, 0.04)
        a[:, :2] /= np.median(a[:, :2], axis=0)
    # Search all allowed velocities for every exposure, with no phase window.
    ix = np.arange(-560, 561)
    x = ix * DV
    b = np.array([s.ccf(v, a, ix) for s in bands])
    z = smooth(b.sum(axis=0), 1.5, axis=1)
    sel = np.where(abs(x) <= 160)[0]
    m = np.arange(len(raw))
    j = sel[np.argmax(z[:, sel], axis=1)]
    offset = 0.5 * (z[m, j - 1] - z[m, j + 1]) / (z[m, j - 1] - 2 * z[m, j] + z[m, j + 1])
    peaks = x[j] + DV * np.where(abs(offset) > 0.5, 0, offset)
    side = (abs(x) > 240) & (abs(x) < 800)
    # Sideband RMS units here are descriptive, not calibrated Gaussian sigma.
    strength = z[m, j] / np.std(z[:, side], axis=1)
    positive = (b[:, m, j] > 0).sum(axis=0)
    return peaks, v, strength, positive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("uves"))
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("recovered.csv"))
    opt = parser.parse_args()
    if opt.output.exists():
        parser.error("Choose an unused output path")
    with open(HERE / "uv_manifest.csv", encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    if opt.fetch:
        opt.cache.mkdir(parents=True, exist_ok=True)
    pk, v, z, pos = extract(rows, opt.cache, opt.fetch)
    with opt.output.open("x", encoding="utf8", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(
            [
                "id",
                "peak_kms",
                "A_kms",
                "B_kms",
                "observer_kms",
                "height_over_side_RMS",
                "positive_bands",
            ]
        )
        for r, p, vs, s, n in zip(rows, pk, v, z, pos):
            wr.writerow([r["id"], f"{p:.6f}", *(f"{x:.6f}" for x in vs), f"{s:.3f}", int(n)])
            print(r["id"], f"{p:8.3f} km/s  {s:5.1f} sideband RMS   {n:2d}/11 bands positive")


if __name__ == "__main__":
    main()
