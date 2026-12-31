"""Optional pixel-level replay for the two 1996 UCLES frames.

Uses the archived optical-shape seed, predicted hot-pair ephemeris and
geometry in calibration.json. Fit the wavelength scale separately on
complementary spectral orders. The faint-star velocity is free. The first
201 columns of every profile come from a full velocity scan. Four
preselected reference velocities are scored separately at the end.
See README.md for assumptions, data credits, and the original freeze.
"""

from pathlib import Path
from functools import lru_cache
import argparse, csv, hashlib, io, json, os, tarfile

for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np
from astropy.io import fits
from scipy import ndimage as ndi, signal
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
PARAM = json.loads((HERE / "calibration.json").read_text())
leverage = {int(k): v for k, v in PARAM["leverage"].items()}
geom = {int(k): v for k, v in PARAM["geom"].items()}
hot = {}
cache = None


def acquire(folder, fetch):
    with (HERE / "aat_manifest.csv").open() as f:
        rows = {r["file"]: r for r in csv.DictReader(f)}

    frames = {f"199606071000{i}.fits" for i in (60, 61, 64, 65, 66)}
    models = {f"ph{i}.fits" for i in ("wave", "5800", "6500", "9000", "9200")}
    if set(rows) != frames | models:
        raise ValueError("Unexpected 1996 file list")
    for name in models:
        if not rows[name]["source"].startswith(
            "https://phoenix.astro.physik.uni-goettingen.de/data/v1.0/HiResFITS/"
        ):
            raise ValueError("Unexpected PHOENIX archive")

    def verify(name, data):
        if (
            len(data) != int(rows[name]["bytes"])
            or hashlib.sha256(data).hexdigest() != rows[name]["sha256"]
        ):
            raise ValueError(f"Unexpected file or archive revision: {name}")

    def save(name, data):
        verify(name, data)
        with (folder / name).open("xb") as f:
            f.write(data)

    missing = []
    for name in rows:
        path = folder / name
        if path.exists():
            verify(name, path.read_bytes())
        else:
            missing.append(name)
    if not missing:
        return
    if not fetch:
        raise FileNotFoundError(f"Missing {missing}. Supply FITS files or add --fetch.")
    import requests

    folder.mkdir(exist_ok=True, parents=True)
    ids = [int(x[:-5]) for x in missing if x[0].isdigit()]
    if ids:
        r = requests.post(
            "https://archives.datacentral.org.au/api/download/", json={"aat_ids": ids}, timeout=160
        )
        r.raise_for_status()
        with tarfile.open(fileobj=io.BytesIO(r.content), mode="r:gz") as arc:
            for item in arc:
                if not item.isfile() or item.size > 2600000:
                    continue
                data = arc.extractfile(item).read()
                header = fits.Header.fromfile(io.BytesIO(data))
                key = int(
                    header["UTDATE"].replace(":", "") + "1" + str(int(header["RUN"])).zfill(5)
                )
                if key in ids:
                    save(str(key) + ".fits", data)
    for name in missing:
        if name.startswith("ph"):
            r = requests.get(rows[name]["source"], timeout=120)
            r.raise_for_status()
            save(name, r.content)
    acquire(folder, False)


# The 1996 setup has a smooth overscan but no master bias.
Y = np.arange(1024)
X = np.arange(512)
gain = 1.36  # e-/ADU
noise = 3.6  # e-

flat96 = (19960607100064, 19960607100065, 19960607100066)

c = 299792.458
M = np.arange(34)


def masterbias(old=True):
    assert old
    return np.zeros((1024, 512))


def frame(key):
    p = cache / (str(key) + ".fits")
    d = fits.getdata(p).astype(float)
    # Bad/saturated 65535 on CCD May 2000; allow for float scaling variations.
    d[d > 65520] = np.nan
    o = np.nanmedian(d[:, 514:], axis=1)
    o = ndi.gaussian_filter1d(o, 12.0)
    return d[:, :512] - o[:, None]


@lru_cache(maxsize=2)
def masterflat(old=False):
    assert old
    ids = flat96
    f = np.array([frame(k) for k in ids]) - masterbias(old)
    rel = np.nanmedian(f, axis=(1, 2))
    return np.nanmedian(f / rel[:, None, None], axis=0) * np.nanmedian(rel)


def gap_spline(f):
    # Identify interorder gaps in regularly spaced row bins.
    yy = np.arange(15.5, 1024, 32)
    ans = []
    for yp in yy:
        r = int(yp) - 15
        v = np.nanmedian(f[r : r + 32], axis=0)
        g = ndi.gaussian_filter1d(v, 0.8)
        p = signal.find_peaks(-g, distance=9, prominence=0.03 * g.max())[0]
        if np.median(p[:1]) < 4 or p[0] > 9:
            p = p[(p > 6) & (p < 500)]
        q = p + 0.5 * (g[p - 1] - g[p + 1]) / (g[p - 1] - 2 * g[p] + g[p + 1])
        ans.append(q)
    n = int(np.median([len(t) for t in ans]))
    ok = np.array([len(t) == n for t in ans])
    if ok.sum() < len(yy) * 0.7:
        print("irregular gaps", [(len(t), round(t[0], 1), round(t[-1], 1)) for t in ans])
    assert ok.sum() >= len(yy) * 0.7
    z = np.array([t for t in ans if len(t) == n])
    assert np.max(np.ptp(z, axis=0)) < 10
    p = np.polynomial.Polynomial
    # Fit each gap independently, ensuring smooth curvature.
    coef = np.polynomial.polynomial.polyfit((yy[ok] - 512) / 512, z, 3)
    gaps = np.polynomial.polynomial.polyval((Y - 512) / 512, coef)
    rms = np.sqrt(
        np.mean((z.T - np.polynomial.polynomial.polyval((yy[ok] - 512) / 512, coef)) ** 2)
    )
    return gaps, rms


@lru_cache(maxsize=2)
def trace(old=False):
    g = gap_spline(masterflat(old))[0]
    return (g[1:] + g[:-1]) / 2


def samples(d, x, v):
    i = np.floor(x + 0.5).astype(int)[..., None] + v
    y = np.arange(x.shape[-1])[None, :, None]
    return d[y, i], i


def air(w):
    s2 = (1e4 / w) ** 2
    return w / (1 + 0.0000834254 + 0.02406147 / (130 - s2) + 0.00015998 / (38.9 - s2))


def q(w, m):
    return c * np.log(w * m / (4375.916 * 130.0))


def qw(v, m):
    return (4375.916 * 130.0 / m) * np.exp(v / c)


def matrix(m, y, dx=0.0, degree=4):
    v = (m - 130) / 18.0
    u = (y - 512) / 512.0
    a = [u**i * v**j for i in range(degree + 1) for j in range(degree + 1 - i)]
    if np.ndim(dx):
        a.extend([dx * u**i * v**j for i in range(3) for j in range(3 - i)])
        a.extend([dx * dx, dx * dx * v, dx * dx * u])
    return np.stack(a, axis=-1)


def optics_matrix(x, y, dx):
    return matrix((x - 254.0) / 244.0 * 18.0 + 130, y, dx)


def gauss(x, s=17, axis=1):
    return ndi.gaussian_filter1d(x, s, axis=axis, mode="nearest", truncate=3.0)


def gap_sky(f, g):
    # Smooth low-count estimate beside each flat-registered order, interpolated.
    b, _ = samples(f, g, np.arange(-1, 2))
    b = np.where(np.isfinite(b), b, 1.0e6)
    mn = ndi.percentile_filter(b, 40, size=(1, 11, 3), mode="nearest")[:, :, 1]
    return gauss(mn, s=24)


@lru_cache(maxsize=2)
def properties(old=False):
    f = masterflat(old)
    x = trace(old)
    g, _ = gap_spline(f)
    flatg = gap_sky(f, g)
    flatg = (flatg[:-1] + flatg[1:]) * 0.5
    slit, ix = samples(f, x, np.arange(-5, 6))
    # remove common illumination pattern along dispersion for pixel gain variations.
    v = np.nanmedian(slit[:, :, 3:8], axis=2)
    y = np.arange(1024)[None, :, None]
    b = ndi.median_filter(f, size=(7, 1), mode="nearest")
    d = f / np.maximum(gauss(b, 4, axis=0), 1.0)
    d = d[y, ix]
    bad = (~np.isfinite(d)) | (d < 0.90) | (d > 1.10)
    d[bad] = 1.0
    u = np.maximum(0, (slit / d - flatg[:, :, None]) / (v - flatg)[:, :, None]).clip(0, 1.05)
    return x, g, ix, d, u, bad


def extract(k, old=False, add=None, quiet=False):
    f = frame(k) - masterbias(old)
    if add is not None:
        f = f + add
    # Read all slit pixels in a fixed window relative to detector x.
    x, g, ix, ff, sky_profile, defects = properties(old)
    sky = gap_sky(f, g)
    back = 0.5 * (sky[:-1] + sky[1:])
    a = f[Y[None, :, None], ix]
    valid = np.isfinite(a) & ~defects
    a = np.where(valid, a, 0)
    b = (a - back[:, :, None]) / ff
    dx = ix - x[:, :, None]
    # Empirical smooth profile at each fixed CCD column. Reject cosmic rays
    # by local high excursions for profile estimation only.
    local = ndi.median_filter(np.where(np.isfinite(f), f, 1.0e6), size=(9, 1), mode="nearest")
    sf = gauss(local, 14, axis=0)
    sm = sf[Y[None, :, None], ix] - back[:, :, None]
    sm = np.clip(sm, 0, None)
    p = sm / np.sum(sm, axis=2, keepdims=True).clip(min=10.0)
    # Normalize near edges, exclude bad pixel sensitivity in fitted throughput.
    v = ((noise / gain) ** 2 + np.maximum(0.0, sf[Y[None, :, None], ix]) / gain + 0.5**2) / ff**2
    # Optical correlation from slit tilt changes a symmetrically extracted line
    # slightly, so register at the extracted intensity-weighted x.
    xc = np.sum(p * dx, axis=2)
    # Joint and weighted-optimal extraction. Reject *positive* detector defects
    # one per pass using leverage-adjusted standardized residuals.
    good = valid.copy()
    ns = np.sum(~valid)
    for n in range(5):
        wt = good / v
        pp = np.sum(wt * p * p, axis=2).clip(min=1.0e-10)
        star = np.sum(wt * p * b, axis=2) / pp
        res = (b - p * star[:, :, None]) / np.sqrt(
            v * np.maximum(0.04, 1 - wt * p * p / pp[:, :, None])
        )
        if n == 4:
            break
        j = np.argmax(np.where(good, res, -np.inf), axis=-1)
        kick = (np.arange(11) == j[:, :, None]) & (res > 5.5) & good
        good &= ~kick
    cosmic = valid & ~good
    # Formal uncorrelated pixel variance; continuum and model errors separately.
    err = 1 / np.sqrt(pp)
    stw = np.sum(wt * p * sky_profile, axis=2)
    ssw = np.sum(wt * sky_profile**2, axis=2)
    by = np.sum(wt * b * sky_profile, axis=2)
    den = (ssw - stw**2 / pp).clip(min=1.0e-10)
    skyflux = (by - stw * star) / den
    skyerr = 1 / np.sqrt(den)
    joint = star - (stw / pp) * skyflux
    jerr = np.sqrt(err**2 + (stw / pp * skyerr) ** 2)
    # Alternative box extraction ±2.5 binned columns with fractional edges.
    frac = (3.0 - np.abs(dx - xc[:, :, None])).clip(0, 1) * good
    norm = np.sum(frac * p, axis=2).clip(min=0.01)
    box = np.sum(b * frac, axis=2) / norm
    boxerr = np.sqrt(np.sum(frac**2 * v, axis=2)) / norm
    # Slit wings only, independent of the inner two columns.
    wing = (np.abs(dx - xc[:, :, None]) > 3) & (np.abs(dx) < 4.8) & good
    nw = np.sum(wing, axis=2).clip(min=1)
    wings = np.sum(wing * b, axis=2) / nw
    wingerr = np.sqrt(np.sum(wing * v, axis=2)) / nw
    keep = (
        (np.sum(good * p, axis=2) > 0.78)
        & (np.max(np.where(good, np.abs(res), 0), axis=2) < 6.5)
        & (Y > 10)
        & (Y < 1013)
    )
    keepj = keep & (jerr < 3 * err) & (ssw > 0) & (np.sum(good, axis=2) >= 7)
    keepw = keep & (np.sum(wing, axis=2) >= 2)
    ret = dict(
        raw=star,
        unc=err,
        keep=keep,
        xc=xc,
        back=back,
        joint=joint,
        jerr=jerr,
        keepj=keepj,
        sky=skyflux,
        skyerr=skyerr,
        box=box,
        boxerr=boxerr,
        wings=wings,
        wingerr=wingerr,
        keepw=keepw,
    )
    assert old
    if not quiet:
        print(
            k,
            "defects",
            ns,
            "masked CR pixels",
            np.sum(cosmic),
            "frac kept",
            round(keep.mean(), 3),
            "SNR",
            np.round(np.percentile((star / err)[keep], [10, 50, 90]), 1),
            "offset",
            np.round(np.percentile(xc[keep], [5, 50, 95]), 2),
            "mean sky at slit edges",
            round(np.median(wings[keepw]), 1),
            "med sky joint",
            round(np.median(skyflux[keepj]), 1),
            flush=True,
        )
    return ret


# Stellar templates and per-order continuum removal.
basewave = 3800.0
dvel = 0.75
axis = np.arange(0, c * np.log(5250 / basewave), dvel)
wlaxis = basewave * np.exp(axis / c)
mask0 = (
    (3933.66, 6.0),
    (3968.47, 12.0),
    (4101.74, 13.0),
    (4340.47, 14.0),
    (4363.21, 3.0),
    (4428.0, 3.0),
    (4861.35, 15.0),
    (4958.91, 3.0),
    (5006.84, 3.0),
)


def masklist(w, ranges=mask0):
    bad = np.zeros_like(w, bool)
    for center, width in ranges:
        bad |= abs(w - center) < width
    return ~bad


def robust_top(y, step=dvel, block=270.0, q=95):
    n = max(1, int(round(block / step)))
    m = len(y) // n
    ys = y[: m * n].reshape(m, n)
    top = np.percentile(ys, q, axis=1)
    return np.interp(
        np.arange(len(y)), (np.arange(m) + 0.5) * n - 0.5, ndi.gaussian_filter1d(top, 0.8)
    )


def rotate(y, s, step=dvel, e=0.6):
    if s <= step:
        return y
    d = np.arange(-int(s / step), int(s / step) + 1) * step / s
    t = (1.0 - d * d).clip(min=0.0)
    k = 2 * (1 - e) * np.sqrt(t) + 0.5 * np.pi * e * t
    return ndi.convolve1d(y, k / k.sum(), mode="nearest")


@lru_cache(maxsize=10)
def source(t=9200):
    w = fits.getdata(cache / "phwave.fits").astype(float)
    y = fits.getdata(cache / f"ph{t}.fits").astype(float)
    keep = (w > 3700) & (w < 5300)
    return np.interp(wlaxis, air(w[keep]), y[keep])


@lru_cache(maxsize=115)
def spectral(t=9200, vsini=0.0, inst=2.55, smear=0.0, hp=72.0):
    y = source(t)
    y = rotate(y, vsini)
    s = max(1.7, np.sqrt(inst**2 + smear**2 / 12))
    f = ndi.gaussian_filter1d(y, s / dvel)
    cont = robust_top(f)
    low = ndi.gaussian_filter1d(f, hp / dvel, truncate=3.0)
    # Use local continuum at this wavelength, before high-pass subtraction.
    return (low - f) / cont


def shifted(template, x, v=0.0):
    # monotone uniform velocity grid. x is in km/s.
    p = (x - v) / dvel
    i = np.floor(p).astype(int).clip(0, len(template) - 2)
    f = p - i
    return template[i] * (1.0 - f) + template[i + 1] * f


def obs(k, method="raw", hp=72.0, mask=True, flux0=None, data=None):
    assert data is not None
    w = data["w"] * (1.0 + data["bary"] / c)
    r, ek, vk = {
        "raw": ("raw", "unc", "keep"),
        "box": ("box", "boxerr", "keep"),
        "joint": ("joint", "jerr", "keepj"),
        "sky": ("sky", "skyerr", "keepj"),
        "wings": ("wings", "wingerr", "keepw"),
    }[method]
    raw = data[r] if flux0 is None else flux0
    e = data[ek]
    keep = data[vk].copy()
    # Smooth robust continuum for the stellar trace. Off-source placed on same scale.
    f = data["raw"]
    med = ndi.median_filter(f, size=(1, 9), mode="nearest")
    outlier = (f > med + 5 * data["unc"]) | (f < 0.0)
    keep &= ~outlier
    keep &= np.isfinite(raw) & np.isfinite(e) & (e > 0)
    flux = np.where(keep, raw, 0)
    u = hp / 3.0
    # Additive high-pass projection should not change S/N near deep broad wings.
    weight = gauss(keep.astype(float), u).clip(min=0.2)
    b = gauss(flux, u) / weight
    den = gauss(np.where(keep, f, 0.0), u) / weight
    cont = np.maximum(den, 10)
    yy = (b - flux) / cont
    sig = e / cont
    keep &= (den > 12.0) & (sig > 1.0e-4) & (sig < 0.7) & (weight > 0.55)
    if mask:
        keep &= masklist(w)
    keep &= (Y[None, :] > 21) & (Y[None, :] < 1000)
    return dict(
        x=c * np.log(w / basewave), w=w, y=yy, sig=sig, keep=keep, cont=cont, k=k, method=method
    )


def subset(o):
    g = o["keep"]
    return [o[t][g] for t in ("x", "y", "sig")]


def smear(k):
    r = leverage[k]
    ex = 1800.0
    phase = float(r["pred_phase"])
    return round(abs(np.cos(2 * np.pi * phase)) * ex * 108.8 * 2 * np.pi / (4.909851 * 86400), 1)


def pred(k):
    return np.array([float(leverage[k][p]) for p in ["pred_v1", "pred_v2"]])


def pairfit(o, vs=(17.0, 3.0), t=(9200, 9200), inst=2.55, hp=72.0, returnres=False):
    x, y, e = subset(o)
    k = o["k"]
    templates = [spectral(tt, v, inst=inst, smear=smear(k), hp=hp) for tt, v in zip(t, vs)]
    p = pred(k)

    def residual(q):
        model = q[2] * shifted(templates[0], x, q[0]) + q[3] * shifted(templates[1], x, q[1])
        return (y - model) / e

    result = least_squares(
        residual,
        np.r_[p, 0.5, 0.5],
        bounds=(np.r_[p - 18, 0.05, 0.05], np.r_[p + 18, 1.0, 1.0]),
        loss="soft_l1",
        f_scale=2.0,
        x_scale=[5, 5, 0.4, 0.4],
    )
    unc = np.sqrt(np.diag(np.linalg.pinv(result.jac.T @ result.jac)))
    if returnres:
        return result.x, unc, result.fun
    return result.x, unc


vg = np.arange(-150.0, 150.01, 1.5)
ng = 32


def gamma(k):
    a = hot[k]
    return (109.28 * a["v1"] + 108.23 * a["v2"]) / (109.28 + 108.23)


def eval_many(template, x, vlist=vg):
    # velocities in integer steps of dvel
    indices = np.rint(vlist / dvel).astype(int)
    assert np.allclose(indices * dvel, vlist)
    p = x / dvel
    q = p.astype(int)
    t = p - q
    i = q[:, None] - indices
    return template[i] * (1.0 - t[:, None]) + template[i + 1] * t[:, None]


def basis(o, k, j, mask=None, hp=72.0, htemp=9200, systematics=True):
    g = o["keep"][j].copy()
    if mask is not None:
        g &= mask
    x, y, e = [o[t][j, g] for t in ("x", "y", "sig")]
    if len(x) < 100:
        return
    u = (x - np.mean(x)) / max(50.0, np.ptp(x))
    H = [np.ones_like(x), u, u**2]
    mismatch = np.zeros_like(e)
    for i, v in enumerate((17.0, 3.0)):
        v0 = hot[k]["v" + str(i + 1)]
        tmp = spectral(htemp, v, smear=smear(k), hp=hp)
        a = shifted(tmp, x, v0)
        h = shifted(tmp, x, v0 + 1.0) - shifted(tmp, x, v0 - 1.0)
        urot = shifted(spectral(htemp, v + 5.0, smear=smear(k), hp=hp), x, v0) - a
        utemp = shifted(spectral(9000, v, smear=smear(k), hp=hp), x, v0) - a
        H.extend([a, h, urot, utemp])
        mismatch += np.square(0.18 * a) + np.square(0.15 * h) + np.square(0.25 * utemp)
    if o["method"] in ["sky", "wings"]:
        mismatch *= 0.04
    if systematics:
        e = np.sqrt(e**2 + mismatch + 0.0015**2)
    A = np.stack(H, axis=1) / e[:, None]
    Q, R = np.linalg.qr(A, mode="reduced")
    b = y / e
    r = b - Q @ (Q.T @ b)
    return x - gamma(k), Q, e, r, g


def score(o, j, basis_vals, tmp):
    x, Q, e, r, g = basis_vals
    U = eval_many(tmp, x) / e[:, None]
    # Frisch-Waugh-Lovell projection. r already orthogonal to the nuisance space.
    g = U.T @ r
    d = np.sum(U * U, axis=0) - np.sum((Q.T @ U) ** 2, axis=0)
    return g, d


def expected(k):
    return float(geom[k]["sky_pair_kms"])


def peak(v, z):
    i = np.argmax(z)
    if i == 0 or i == len(z) - 1:
        return v[i]
    h = (v[i + 1] - v[i - 1]) / 2.0
    a, b, d = z[i - 1 : i + 2]
    return v[i] + h * 0.5 * (a - d) / (a - 2 * b + d)


def make_basis(o, j, variant="base", hp=72.0, sk=None):
    k = o["k"]
    if variant in ("mask", "mask2"):
        bound = 0.04 if variant == "mask" else 0.018
        x = o["x"][j]
        ok = np.ones_like(x, dtype=bool)
        for i, s in enumerate((17.0, 3.0)):
            tmp = spectral(9200, s, smear=smear(k), hp=hp)
            for dv in (-3.0, 0.0, 3.0):
                hotstrength = shifted(tmp, x, hot[k]["v" + str(i + 1)] + dv)
                ok &= abs(hotstrength) < bound
    else:
        ok = None
    b = basis(o, k, j, mask=ok, hp=hp)
    if b is None:
        return
    x, Q, e, r, g = b
    if sk is not None:
        H = [Q]
        aa = spectral(5800, 2.0, hp=hp)
        extra = [shifted(aa, x, sk)]
        if variant != "solar1":
            extra.append(shifted(aa, x, sk + 1.0) - shifted(aa, x, sk - 1.0))
        if variant == "solar4":
            extra.extend([shifted(spectral(t, 4.0, hp=hp), x, sk) for t in (5000, 6500)])
            extra.extend([shifted(spectral(5800, 7.5, hp=hp), x, sk)])
        H.append(np.stack(extra, axis=1) / e[:, None])
        Q, _ = np.linalg.qr(np.concatenate(H, axis=1), mode="reduced")
        r = r - Q @ (Q.T @ r)
    return x, Q, e, r, g


def skymeasure(k, data=None):
    o = obs(k, "sky", data=data)
    spec = spectral(5800, 0.0)
    pr = np.zeros((2, len(vg)))
    for j in range(len(M)):
        b = basis(o, k, j)
        if b is None:
            continue
        pr += np.array(score(o, j, b, spec))
    x = expected(k)
    use = abs(vg - x) < 7.0
    s = pr[0] / np.sqrt(np.maximum(pr[1], 1.0))
    peakv = peak(vg[use], s[use])
    h = s[use].max()
    return (peakv if h >= 4.0 else x), h, peakv


# Cross-fitted registration using only the two hot stars.
H = (19960607100060, 19960607100061)
Hforecast = {H[0]: 29.3183, H[1]: 29.2371}
Hnull = {H[0]: -12.7151, H[1]: -12.7991}
fold = np.arange(34) // 4 % 2
order_coords = (np.arange(34) - 16.5) / 16.5
coarsegrid = np.arange(-300.0, 300.001, 1.5)


def center(k):
    return float(leverage[k]["pred_gamma"])


def rel(k):
    a = pred(k)
    g = (109.28 * a[0] + 108.23 * a[1]) / (109.28 + 108.23)
    return a - g


def starts(k, dat, dm=0, mode="4120"):
    old = k in H
    m0 = 126 if old else 130
    w0 = 4511.0 if old else 4375.916
    # Detector reference center m0 at x ≈ 254 for both flat fields.
    m = np.arange(34) + m0 - 18 + dm
    xx = trace(old)[:, 512, None]
    coeffs = PARAM
    coef = np.array(coeffs["lamp" + mode])
    coef[0] = q(w0, m0) - 35.0
    A = optics_matrix(xx, Y[None, :], dat["xc"])
    w = qw(A @ coef, m[:, None])
    return w * (1.0 + float(leverage[k]["barycorr_kms"]) / c)


def fields(k, dat, dm=0, mode="4120"):
    w = starts(k, dat, dm, mode)
    raw = obs(k, data={**dat, "w": w, "bary": 0.0})
    x = raw["x"]
    y = raw["y"]
    e = raw["sig"]
    # Reject any overlap plus a 130 km/s margin from registration.
    ok = raw["keep"] & (w > 3900.0) & (w < 5230.0)
    for j in range(len(fold)):
        for l in [j - 1, j + 1]:
            if l >= 0 and l < 34 and fold[j] != fold[l]:
                ok[j] &= (x[j] < x[l].min() - 130.0) | (x[j] > x[l].max() + 130.0)
    use = np.where(ok)
    xx = (trace(k in H)[:, 512] - 254.0) / 244.0
    X = xx[use[0]]
    U = (use[1] - 512) / 512.0
    A = np.stack(
        [np.ones_like(X), X, U, X * X, U * X, U * U, X**3, X * X * U, X * U * U, U**3], axis=-1
    )
    return dict(x=x[use], y=y[use], e=e[use], index=use[0], xgrid=x, A=A, xx=xx)


def hottemplates(k):
    return tuple(spectral(9200, v, inst=2.7, smear=smear(k)) for v in [17.0, 3.0])


def ordercc(k, fields, tmps):
    h = rel(k)
    x = fields["x"]
    y = fields["y"]
    e = fields["e"]
    out = np.zeros((34, 2, len(coarsegrid)))
    for j in range(34):
        g = fields["index"] == j
        if np.sum(g) < 30:
            continue
        t = eval_many(tmps[0], x[g] - h[0], coarsegrid) + eval_many(
            tmps[1], x[g] - h[1], coarsegrid
        )
        t /= e[g, None]
        out[j, 0] = t.T @ (y[g] / e[g])
        out[j, 1] = np.sum(t * t, axis=0)
    return out


def coarse(xv, cc, train):
    zi = np.arange(-150.0, 150.01, 3.0)
    slope = np.arange(-120.0, 120.1, 3.0)
    Z, S = np.meshgrid(zi, slope)
    g = np.zeros_like(Z)
    d = np.zeros_like(Z)
    for j in np.where(train)[0]:
        v = Z + S * xv[j]
        g += np.interp(v, coarsegrid, cc[j, 0])
        d += np.interp(v, coarsegrid, cc[j, 1])
    sc = g / np.sqrt(np.maximum(d, 1.0))
    idx = np.unravel_index(sc.argmax(), sc.shape)
    best = np.array([Z[idx], S[idx]])
    alt = np.max(np.where((np.abs(Z - best[0]) > 25) | (np.abs(S - best[1]) > 25), sc, -np.inf))
    return best, sc[idx], alt


def fine(k, ff, tmps, train, start):
    a, b = tmps
    u1, u2 = rel(k)
    f1 = 108.23 / (108.23 + 109.28)
    x = ff["x"]
    y = ff["y"]
    e = ff["e"]
    A = ff["A"]
    g = train[ff["index"]]
    # Refit on strong A lines only. No cooler template, test order or sky data enter.
    p = np.r_[start, 0.0, np.zeros(7), 0.0, 0.70, 0.70]
    for width in [13.0, 6.0]:
        xi = x - A @ p[:10]
        l1 = shifted(a, xi, u1 - f1 * p[10])
        l2 = shifted(b, xi, u2 + (1.0 - f1) * p[10])
        strength = np.maximum(abs(l1), abs(l2))
        hot = ndi.maximum_filter1d(strength, size=max(3, 2 * int(width / 3) + 1), mode="nearest")
        use = g & (hot > 0.025)
        xx = x[use]
        yy = y[use]
        ee = e[use]
        AA = A[use]

        def residual(p):
            coord = xx - AA @ p[:10]
            t1 = shifted(a, coord, u1 - f1 * p[10])
            t2 = shifted(b, coord, u2 + (1.0 - f1) * p[10])
            pred_y = p[11] * t1 + p[12] * t2
            return np.r_[
                (pred_y - yy) / ee, p[3:10] / np.array([10.0, 8.0, 5.0, 4.0, 3.0, 3.0, 2.0])
            ]

        bound = np.array([45.0, 45.0, 24.0, 16.0, 12.0, 10.0, 10.0, 10.0, 10.0, 10.0, 12.0])
        anch = np.r_[start, np.zeros(9)]
        fit = least_squares(
            residual,
            p,
            loss="soft_l1",
            f_scale=2.0,
            bounds=(np.r_[anch - bound, 0.1, 0.1], np.r_[anch + bound, 1.2, 1.2]),
            max_nfev=32,
        )
        p = fit.x
    return p, int(use.sum()), np.percentile(np.abs(fit.fun), 68), fit.optimality


def registration(k, dat, mode="4120", aliases=True, verbose=False):
    tmps = hottemplates(k)
    ff = fields(k, dat, mode=mode)
    cc = ordercc(k, ff, tmps)
    alt = []
    if aliases:
        for dm in (-1, 1):
            trial = fields(k, dat, dm=dm, mode=mode)
            alt.append(ordercc(k, trial, tmps))
    x = ff["xgrid"].copy()
    xx = ff["xx"][:, None]
    u = (Y[None, :] - 512) / 512
    full = np.stack(
        np.broadcast_arrays(
            np.ones_like(x), xx, u, xx * xx, u * xx, u * u, xx**3, xx * xx * u, xx * u * u, u**3
        ),
        axis=-1,
    )
    reports = []
    for i in [0, 1]:
        train = fold != i
        best, val, second = coarse(ff["xx"], cc, train)
        ctrl = max([coarse(ff["xx"], a, train)[1] for a in alt], default=0.0)
        p, n, r68, op = fine(k, ff, tmps, train, best)
        correction = full @ p[:10]
        x[~train] -= correction[~train]
        reports.append(
            dict(
                fold=i,
                zero=best[0],
                slope=best[1],
                coarse=val,
                second=second,
                alias=ctrl,
                params=p,
                n=n,
                r68=r68,
                optimality=op,
            )
        )
        if verbose:
            print(
                k,
                "held fold",
                i,
                "z,slope",
                best.round(1),
                "score,alt,wrong m",
                np.round([val, second, ctrl], 1),
                "n",
                n,
                "p",
                p.round(2),
                flush=True,
            )
    wave = basewave * np.exp((x + center(k)) / c)
    limits = (wave > 3900.0) & (wave < 5230.0)
    return {
        **dat,
        "w": wave,
        "bary": 0.0,
        **{key: dat[key] & limits for key in ("keep", "keepj", "keepw")},
    }, reports


def held_quality(k, d):
    o = obs(k, data=d)
    out = []
    for i in (0, 1):
        subset = {**o, "keep": o["keep"] & (fold == i)[:, None]}
        par, err, r = pairfit(subset, returnres=True)
        a = par[:2] - pred(k)
        out.append([a[0], a[1], *par[2:], np.percentile(abs(r), 68), subset["keep"].sum()])
    return np.array(out)


hbands = np.linspace(np.log(4000.0), np.log(5231.0), ng + 1)


def station(k):
    return float(leverage[k]["barycorr_kms"]) - center(k)


def anchored(k):
    a, b = rel(k) + center(k)
    hot[k] = dict(v1=a, v2=b)


def sky_location(k, d):
    # Determine the velocity of off-source scattered sunlight, if detectable.
    sk, h, x = skymeasure(k, data=d)
    return sk, h, x


def hscore(k, dat, method="joint", sk=None, temp=6500, vs=7.5, variant="base", extras=None):
    o = obs(k, method, data=dat)
    tmp = spectral(temp, vs)
    if extras is None:
        extras = []
    g = np.zeros((ng, len(vg) + len(extras)))
    d = np.zeros_like(g)
    for j in range(len(M)):
        mask = (o["w"][j] > 4000) & (o["w"][j] < 5230)
        b = make_basis(o, j, variant=variant, sk=sk)
        if b is None:
            continue
        x, Q, e, r, ok = b
        use = mask[ok]
        if not np.all(use):
            keep = o["keep"].copy()
            keep[j] &= mask
            b = make_basis({**o, "keep": keep}, j, variant=variant, sk=sk)
            if b is None:
                continue
            x, Q, e, r, ok = b
        U = eval_many(tmp, x)
        if len(extras):
            U = np.column_stack([U] + [shifted(tmp, x, v) for v in extras])
        U /= e[:, None]
        U -= Q @ (Q.T @ U)
        groups = np.searchsorted(hbands, np.log(o["w"][j, ok]), side="right") - 1
        assert np.min(groups) >= 0 and np.max(groups) < ng
        for ix in np.unique(groups):
            z = groups == ix
            part = U[z]
            g[ix] += r[z] @ part
            d[ix] += np.sum(part * part, axis=0)
    return np.stack((g, d))


def hcheck(k, d, reports):
    quality = held_quality(k, d)
    p = [r["params"] for r in reports]
    xx = (trace(k in H)[:, 512, None] - 254.0) / 244.0
    u = (Y[None, :] - 512) / 512.0
    A = np.stack(
        np.broadcast_arrays(
            np.ones((34, 1024)), xx, u, xx * xx, u * xx, u * u, xx**3, xx * xx * u, xx * u * u, u**3
        ),
        axis=-1,
    )
    dd = A @ (p[0] - p[1])[:10]
    return quality, np.percentile(np.abs(dd), [50.0, 90.0, 95.0, 99.0])


nm = len(vg)


def hvels(k):
    return np.array([Hforecast[k], Hnull[k], expected(k), station(k)])


mu = np.mean([hvels(k) for k in H], axis=0)
control = (
    (abs(vg - mu[1]) <= 10.0)
    | (abs(vg - mu[2]) <= 3.0)
    | (abs(vg - mu[3]) <= 3.0)
    | (abs(vg) <= 3.0)
)
configs = [
    ("primary", "joint", False, 6500, 7.5, "base"),
    ("solar_correlation", "joint", False, 5800, 2.0, "base"),
    ("raw", "raw", False, 6500, 7.5, "base"),
    ("solar_projected", "raw", True, 6500, 7.5, "base"),
    ("box", "box", True, 6500, 7.5, "base"),
    ("mask", "joint", True, 6500, 7.5, "mask"),
    ("sky", "sky", False, 6500, 7.5, "base"),
    ("wings", "wings", False, 6500, 7.5, "base"),
]


def calonly(k, d, verbose=True):
    calibrated, regs = registration(k, d, verbose=verbose)
    qc, diff = hcheck(k, calibrated, regs)
    o = obs(k, "joint", data=calibrated)
    sn = float(np.median(1.0 / o["sig"][o["keep"]]))
    folds = []
    for i, r in enumerate(regs):
        ca = qc[i]
        orderpass = (
            r["coarse"] >= 20.0
            and r["coarse"] >= 2.0 * r["alias"]
            and r["coarse"] >= 1.1 * r["second"]
            and abs(r["zero"]) < 150.0
            and abs(r["slope"]) < 120.0
        )
        fitpass = (
            np.max(np.abs(ca[:2])) <= 3.5
            and np.min(ca[2:4]) >= 0.15
            and ca[4] <= 2.0
            and ca[5] >= 7000
            and r["n"] >= 1500
        )
        folds.append(bool(orderpass and fitpass))
    qa = all(folds) and sn >= 12.0 and diff[2] <= 4.0
    report = dict(
        aat_id=k,
        qa=bool(qa),
        passes=folds,
        joint_snr=sn,
        differential=diff.tolist(),
        held_out_A_checks=qc.tolist(),
        fits=[{**a, "params": a["params"].tolist()} for a in regs],
    )
    if verbose:
        print(
            "QA",
            k,
            "sn",
            round(sn, 2),
            "held hot v,scale,r68,n",
            qc.round(3),
            "fold diff",
            diff.round(3),
            "passes",
            qa,
            flush=True,
        )
    return calibrated, report


def profiles(k, d, verbose=True):
    anchored(k)
    sk, h, w = sky_location(k, d)
    controls = dict(aat_id=k, sky_guess=expected(k), sky_measured=w, sky_score=h, sky_used=sk)
    if verbose:
        print("slit", controls)
    out = {}
    for name, method, usesky, t, v, mode in configs:
        out[name] = hscore(
            k,
            d,
            method=method,
            sk=(sk if usesky else None),
            temp=t,
            vs=v,
            variant=mode,
            extras=hvels(k),
        )
    return out, controls


def vals(a):
    g, d = a[:, 0].sum(axis=0), a[:, 1].sum(axis=0)
    z = g.sum(axis=0) / np.sqrt(d.sum(axis=0))
    f = g.sum(axis=0) / d.sum(axis=0)
    j = np.argmax(z[:nm])
    x = peak(vg, z[:nm])
    return g, d, z, f, j, x


def signmax(a, N=19999, seed=1999580):
    g, d, z, f, j, x = vals(a)
    rng = np.random.default_rng(seed)
    signs = rng.choice([-1.0, 1.0], size=(N, ng))
    Z = signs @ g / np.sqrt(d.sum(axis=0))
    M = Z[:, :nm].max(axis=1)
    return dict(
        p_max=(1.0 + np.sum(M >= z[j])) / (1.0 + N),
        p_fixed=(1.0 + np.sum(Z[:, nm] >= z[nm])) / (1.0 + N),
        q95=float(np.quantile(M, 0.95)),
        q99=float(np.quantile(M, 0.99)),
    )


def sample_peaks(x, z):
    idx = z.argmax(axis=1)
    j = idx.clip(1, len(x) - 2)
    t = np.arange(len(z))
    a, b, d = z[t, j - 1], z[t, j], z[t, j + 1]
    y = x[j] + 0.5 * (x[1] - x[0]) * (a - d) / np.where(a - 2 * b + d == 0, 1.0e-10, a - 2 * b + d)
    return np.where((idx == 0) | (idx == len(x) - 1), x[idx], y)


def bootstrap(a, N=4999, seed=1999581):
    rng = np.random.default_rng(seed)
    r = rng.multinomial(ng, np.ones(ng) / ng, size=N)
    g, d, z, f, j, x = vals(a)
    G = r @ g
    D = r @ d
    s = G / np.sqrt(D.clip(min=1.0e-10))
    peak_all = sample_peaks(vg, s[:, :nm])
    keep = abs(vg - vg[j]) <= 12.0
    nearby = sample_peaks(vg[keep], s[:, :nm][:, keep])
    result = {}
    for name, vec in [
        ("global", peak_all),
        ("local", nearby),
        ("fpeak", G[:, j] / D[:, j]),
        ("ffixed", G[:, nm] / D[:, nm]),
    ]:
        result[name] = np.percentile(vec, [2.5, 16.0, 50.0, 84.0, 97.5]).tolist()
    result["fraction_near"] = float(np.mean(abs(peak_all - mu[0]) <= 10.0))
    return result


def analyze(arr, verbose=True):
    a = arr["primary"]
    g, d, z, f, j, x = vals(a)
    sig = signmax(a)
    boot = bootstrap(a)
    score = z[j]
    indiv = a[:, 0, :, j].sum(axis=1) / np.sqrt(a[:, 1, :, j].sum(axis=1))
    blocks = g[:, j].reshape(4, 8).sum(axis=1) / np.sqrt(d[:, j].reshape(4, 8).sum(axis=1))
    cuts = {}
    cuts["location"] = bool(abs(x - mu[0]) <= 10.0)
    cuts["score"] = bool(score >= 6.0 and z[nm] >= 2.0)
    cuts["replication"] = bool(
        np.min(indiv) >= 1.5 and (g[:, j] > 0).sum() >= 20 and np.sum(blocks > 0) >= 3
    )
    cuts["sign"] = bool(sig["p_max"] <= 0.005)
    cmp = []
    for name in ("primary", "solar_correlation"):
        _, _, s, _, _, _ = vals(arr[name])
        cmp.append(max(0.0, max(s[:nm][control]), max(s[-3:])))
    delta = score**2 - max(cmp) ** 2
    cuts["contrast"] = bool(delta >= 12.0)
    # Non-primary checks only at the selected grid point. No rescue by another peak.
    for name in ("raw", "solar_projected", "box", "mask"):
        _, _, s, amp, _, _ = vals(arr[name])
        cuts[name] = bool(s[j] >= 2.5 and 0.3 * f[j] <= amp[j] <= 2.5 * f[j])
    _, _, sky, sf, _, _ = vals(arr["sky"])
    _, _, wings, wf, _, _ = vals(arr["wings"])
    cuts["spatial"] = bool(sky[j] < 4 and sf[j] < 0.10 * f[j] and wf[j] < 0.25 * f[j])
    detail = dict(
        peak_velocity=float(x),
        grid_velocity=float(vg[j]),
        peak_S=float(score),
        peak_f=float(f[j]),
        fixed_f=float(f[nm]),
        fixed_alternates=z[nm:].tolist(),
        delta=float(delta),
        competitor_S=cmp,
        individual=indiv.tolist(),
        npositive=int(np.sum(g[:, j] > 0)),
        bands=blocks.tolist(),
        signs=sig,
        bootstrap=boot,
        cuts=cuts,
        passed=all(cuts.values()),
    )
    if verbose:
        print(
            "global peak, target",
            x,
            mu[0],
            "distance",
            abs(x - mu[0]),
            "Z,f",
            np.round([score, f[j]], 6),
            "f at target",
            f[nm],
        )
        print("fixed S linked,unrelated,Moon,terrestrial", z[nm:])
        print("individual S", indiv, "n+", (g[:, j] > 0).sum(), "bands", blocks, "sign", sig)
        print("alternative maxima 6500/5800", cmp, "delta", delta)
        print("paired bootstrap nominal", boot)
        for name, data in arr.items():
            _, _, s, amp, best, pv = vals(data)
            print(
                name,
                "peak v,S",
                round(pv, 2),
                round(s[best], 3),
                "at primary",
                round(s[j], 3),
                "f",
                round(amp[j], 6),
                "fixed",
                np.round(s[nm:], 3),
                flush=True,
            )
        print("predeclared spectral gates", cuts, "all passed", all(cuts.values()))
    return detail


def run():
    global cache
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("aat-cache"))
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    cache = args.cache
    acquire(cache, args.fetch)
    data = []
    for key in H:
        r, quality = calonly(key, extract(key, old=True), verbose=False)
        if not quality["qa"]:
            raise ValueError(f"Failed hot-star calibration at {key}")
        data.append(r)
    series = [profiles(key, d, verbose=False)[0] for key, d in zip(H, data)]
    arr = {k: np.stack([v[k] for v in series]) for k in series[0]}
    detail = analyze(arr)
    if not detail["passed"]:
        raise ValueError("One or more original checks failed")
    frozen = np.loadtxt(HERE / "blocks.csv", delimiter=",", skiprows=1)[:, 1:].T.reshape(2, 32, 201)
    live = arr["primary"].sum(axis=0)[:, :, :201]
    scaled = np.max(abs(frozen - live) / (1 + abs(frozen)))
    print("Max scaled difference across 12,864 pooled values", scaled)
    if scaled > 0.005 or abs(detail["peak_velocity"] - 28.008707) > 0.02:
        raise ValueError("Investigate numerical or input differences")
    print("Pixel replay passed.")


if __name__ == "__main__":
    run()
