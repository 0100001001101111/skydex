"""Standalone reproduction script for elara-nh-psf-diameter.

Downloads the 8 calibrated unbinned New Horizons LORRI Elara frames
(NH-J-LORRI-3-JUPITER-V3.0) and the Aug 29, 2006 M7 calibration frame
(NH-X-LORRI-3-LAUNCH-V3.0) from NASA PDS SBN into a temporary directory,
then reproduces:
  1. Corner-star empirical PSF (6 clean persistent stars)
  2. Axis-swap-proof M7 center/corner focus ratios (rx, ry)
  3. Leave-one-out background-star null controls
  4. Combined & per-date Lommel-Seeliger PSF forward-model diameter fits
  5. Preliminary calibrated 20.6°-90.7° phase curve
"""

import os
import tempfile
import urllib.request
import warnings

import astropy.units as u
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, maximum_filter
from scipy.optimize import curve_fit, least_squares
from scipy.signal import fftconvolve

warnings.filterwarnings("ignore")

JUP_BASE = "https://pdssbn.astro.umd.edu/holdings/nh-j-lorri-3-jupiter-v3.0/"
M7_URL = (
    "https://pdssbn.astro.umd.edu/holdings/nh-x-lorri-3-launch-v3.0/"
    "data/20060829_001913/lor_0019139889_0x630_sci.fit"
)

ELARA_IMAGES = [
    ("data/20070227_003485/", "lor_0034855319_0x630_sci.fit", (446.7, 394.5)),
    ("data/20070227_003485/", "lor_0034855320_0x630_sci.fit", (449.8, 390.3)),
    ("data/20070301_003508/", "lor_0035086679_0x630_sci.fit", (515.7, 393.7)),
    ("data/20070301_003508/", "lor_0035086680_0x630_sci.fit", (517.5, 394.5)),
    ("data/20070303_003523/", "lor_0035239919_0x630_sci.fit", (513.9, 476.7)),
    ("data/20070303_003523/", "lor_0035239920_0x630_sci.fit", (510.1, 482.1)),
    ("data/20070305_003539/", "lor_0035398319_0x630_sci.fit", (506.3, 461.5)),
    ("data/20070305_003539/", "lor_0035398320_0x630_sci.fit", (503.0, 467.2)),
]

CLEAN_STARS = [
    (0, 865, 967),
    (1, 868, 963),
    (2, 825, 937),
    (3, 828, 937),
    (6, 946, 231),
    (7, 943, 237),
]

OS = 9
HALF_HI = 7 * OS
COORDS_HI = np.arange(-HALF_HI, HALF_HI + 1, dtype=float) / OS
YY_HI, XX_HI = np.meshgrid(COORDS_HI, COORDS_HI, indexing="ij")
CENTER_HI = float(HALF_HI)
BOX_KERNEL = np.ones((OS, OS), dtype=float) / (OS * OS)
F_SUN_1AU = 176.0
AU_KM = 149597870.7


def download(url, out_path):
  if not os.path.exists(out_path):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp, open(
        out_path, "wb"
    ) as f:
      f.write(resp.read())


def gauss2d(coords, amp, x0, y0, sx, sy, th, bg):
  x, y = coords
  ct, st = np.cos(th), np.sin(th)
  xp = (x - x0) * ct + (y - y0) * st
  yp = -(x - x0) * st + (y - y0) * ct
  return (bg + amp * np.exp(-0.5 * ((xp / sx) ** 2 + (yp / sy) ** 2))).ravel()


def load_frame(path, cx0, cy0, half=7):
  with fits.open(path) as hdul:
    img = hdul[0].data.astype(float)
    err = hdul[1].data.astype(float)
    h = hdul[0].header
  cx, cy = int(round(cx0)), int(round(cy0))
  cut = img[cy - half : cy + half + 1, cx - half : cx + half + 1]
  ecut = err[cy - half : cy + half + 1, cx - half : cx + half + 1]
  yy, xx = np.mgrid[cy - half : cy + half + 1, cx - half : cx + half + 1]
  fb = float(np.nanmedian(ecut[np.isfinite(ecut) & (ecut > 0)]))
  sigma = np.where(np.isfinite(ecut) & (ecut > 0), ecut, fb)

  r_sc = np.array([h["SPCTSCX"], h["SPCTSCY"], h["SPCTSCZ"]], dtype=float)
  r_sun = np.array([h["SPCTSOX"], h["SPCTSOY"], h["SPCTSOZ"]], dtype=float)
  phase = float(
      np.arccos(
          np.clip(
              np.dot(r_sc, r_sun)
              / (np.linalg.norm(r_sc) * np.linalg.norm(r_sun)),
              -1.0,
              1.0,
          )
      )
  )
  v_targ = -r_sc
  ra = np.rad2deg(np.arctan2(v_targ[1], v_targ[0])) % 360.0
  dec = np.rad2deg(np.arcsin(v_targ[2] / np.linalg.norm(v_targ)))
  w = WCS(h)
  xp, yp = w.world_to_pixel(SkyCoord(ra * u.deg, dec * u.deg, frame="icrs"))
  u_los = v_targ / np.linalg.norm(v_targ)
  u_sun = r_sun / np.linalg.norm(r_sun)
  u_sky = u_sun - np.dot(u_sun, u_los) * u_los
  u_sky /= np.linalg.norm(u_sky)
  v_step = u_los + 0.0005 * u_sky
  ra_s = np.rad2deg(np.arctan2(v_step[1], v_step[0])) % 360.0
  dec_s = np.rad2deg(np.arcsin(v_step[2] / np.linalg.norm(v_step)))
  xs, ys = w.world_to_pixel(SkyCoord(ra_s * u.deg, dec_s * u.deg, frame="icrs"))
  dx_sun, dy_sun = float(xs) - float(xp), float(ys) - float(yp)
  nrm = np.hypot(dx_sun, dy_sun)
  scale_urad = np.hypot(h["CD1_1"], h["CD2_1"]) * (np.pi / 180.0) * 1e6
  km_per_px = float(h["SPCTRANG"] * scale_urad * 1e-6)
  return {
      "file": path,
      "utc": h["SPCUTCAL"],
      "date": h["SPCUTCAL"][5:10],
      "cut": cut,
      "sigma": sigma,
      "xx": xx.astype(float),
      "yy": yy.astype(float),
      "x_init": cx0,
      "y_init": cy0,
      "phase": phase,
      "dx_sun": dx_sun / nrm,
      "dy_sun": dy_sun / nrm,
      "km_per_px": km_per_px,
      "rng": float(h["SPCTRANG"]),
      "r_au": float(h["SPCTSORN"] / AU_KM),
      "expt": float(h["EXPTIME"]),
      "psolar": float(h["PSOLAR"]),
  }


def make_psf_kernel(sx, sy, th):
  ct, st = np.cos(th), np.sin(th)
  xp = XX_HI * ct + YY_HI * st
  yp = -XX_HI * st + YY_HI * ct
  k = np.exp(-0.5 * ((xp / sx) ** 2 + (yp / sy) ** 2))
  return k / np.sum(k)


def build_template(d_km, fr, psf_kernel, law="ls"):
  if d_km <= 0.0:
    return fftconvolve(psf_kernel, BOX_KERNEL, mode="same")
  r_px = (d_km / 2.0) / fr["km_per_px"]
  u_c, v_c = XX_HI / r_px, YY_HI / r_px
  r2 = u_c * u_c + v_c * v_c
  inside = r2 <= 1.0
  z = np.zeros_like(r2)
  z[inside] = np.sqrt(1.0 - r2[inside])
  sx = np.sin(fr["phase"]) * fr["dx_sun"]
  sy = np.sin(fr["phase"]) * fr["dy_sun"]
  sz = np.cos(fr["phase"])
  mu0 = u_c * sx + v_c * sy + z * sz
  lit = inside & (mu0 > 0.0)
  img_hi = np.zeros_like(r2)
  if law == "ls":
    img_hi[lit] = mu0[lit] / (mu0[lit] + z[lit] + 1e-12)
  elif law == "lambert":
    img_hi[lit] = mu0[lit]
  else:
    img_hi[lit] = 1.0
  s = np.sum(img_hi)
  if s <= 0.0:
    return fftconvolve(psf_kernel, BOX_KERNEL, mode="same")
  img_hi /= s
  return fftconvolve(
      fftconvolve(img_hi, psf_kernel, mode="same"), BOX_KERNEL, mode="same"
  )


def fit_frame_safe(fr, template, start_xy=None):
  y_all = fr["cut"].ravel()
  s_all = fr["sigma"].ravel()
  xx_all, yy_all = fr["xx"].ravel(), fr["yy"].ravel()
  valid = np.isfinite(y_all) & np.isfinite(s_all) & (s_all > 0.0)
  y_obs = y_all[valid]
  w = 1.0 / s_all[valid]
  w2 = w * w
  sw2 = float(np.sum(w2))
  xx, yy = xx_all[valid], yy_all[valid]
  xr, yr = (fr["x_init"], fr["y_init"]) if start_xy is None else start_xy

  def eval_lin(dx, dy):
    rows = CENTER_HI + (yy - (yr + dy)) * OS
    cols = CENTER_HI + (xx - (xr + dx)) * OS
    m = map_coordinates(
        template, [rows, cols], order=3, mode="constant", cval=0.0
    )
    sm = float(np.sum(w2 * m))
    smm = float(np.sum(w2 * m * m))
    sy = float(np.sum(w2 * y_obs))
    smy = float(np.sum(w2 * m * y_obs))
    det = smm * sw2 - sm * sm
    if det > 1e-18:
      a = (sw2 * smy - sm * sy) / det
      bg = (smm * sy - sm * smy) / det
      if a < 0.0:
        a, bg = 0.0, sy / sw2
    else:
      a, bg = 0.0, sy / sw2
    return a, bg, m

  res = least_squares(
      lambda dxy: (y_obs - (eval_lin(dxy[0], dxy[1])[0] * eval_lin(dxy[0], dxy[1])[2] + eval_lin(dxy[0], dxy[1])[1])) * w,
      x0=[0.0, 0.0],
      bounds=([-2.5, -2.5], [2.5, 2.5]),
      diff_step=1e-3,
      ftol=1e-10,
      xtol=1e-10,
      max_nfev=200,
  )
  a, bg, m = eval_lin(res.x[0], res.x[1])
  chi2 = float(np.sum(((y_obs - (a * m + bg)) * w) ** 2))
  return chi2, (xr + res.x[0], yr + res.x[1]), int(np.sum(valid))


def summarize(d_grid, chi2, dof, label):
  cmin = float(np.min(chi2))
  scale = max(1.0, cmin / dof)
  dchi2 = (chi2 - cmin) / scale
  idx = int(np.argmin(dchi2))
  if 0 < idx < len(d_grid) - 1:
    p = np.polyfit(d_grid[idx - 1 : idx + 2], dchi2[idx - 1 : idx + 2], 2)
    d_best = float(-p[1] / (2.0 * p[0])) if p[0] > 0 else float(d_grid[idx])
  else:
    d_best = float(d_grid[idx])
  lo = (
      float(np.interp(1.0, dchi2[: idx + 1][::-1], d_grid[: idx + 1][::-1]))
      if idx > 0 and np.max(dchi2[: idx + 1]) >= 1.0
      else float(d_grid[0])
  )
  hi = (
      float(np.interp(1.0, dchi2[idx:], d_grid[idx:]))
      if idx < len(d_grid) - 1 and np.max(dchi2[idx:]) >= 1.0
      else float(d_grid[-1])
  )
  print(
      f"  {label:<32} D = {d_best:5.1f} km (-{d_best-lo:4.1f} / +{hi-d_best:4.1f})"
      f" | dchi2(0) = {dchi2[0]:5.1f} | chi2/dof = {cmin/dof:.2f}"
  )


def hg_phi(alpha_deg, g=0.15):
  a = np.deg2rad(alpha_deg)
  sa, t2 = np.sin(a), np.tan(a / 2.0)
  w = np.exp(-90.56 * t2 * t2)
  denom = 0.119 + 1.341 * sa - 0.754 * sa * sa
  p1s = 1.0 - 0.986 * sa / denom
  p1l = np.exp(-3.332 * np.power(np.maximum(t2, 1e-12), 0.631))
  p2s = 1.0 - 0.238 * sa / denom
  p2l = np.exp(-1.862 * np.power(np.maximum(t2, 1e-12), 1.218))
  return (1.0 - g) * (w * p1s + (1.0 - w) * p1l) + g * (
      w * p2s + (1.0 - w) * p2l
  )


def main():
  with tempfile.TemporaryDirectory() as tmp:
    frames = []
    print("Downloading 8 Elara LORRI frames and 1 M7 frame from NASA PDS...")
    for folder, fname, xy in ELARA_IMAGES:
      p = os.path.join(tmp, fname)
      download(JUP_BASE + folder + fname, p)
      frames.append(load_frame(p, xy[0], xy[1]))
    m7_path = os.path.join(tmp, "lor_0019139889_0x630_sci.fit")
    download(M7_URL, m7_path)

    # 1. Baseline corner-star PSF
    star_params = []
    for fidx, sx0, sy0 in CLEAN_STARS:
      with fits.open(frames[fidx]["file"]) as hdul:
        img, err = hdul[0].data.astype(float), hdul[1].data.astype(float)
      h = 6
      cut = img[sy0 - h : sy0 + h + 1, sx0 - h : sx0 + h + 1]
      ecut = err[sy0 - h : sy0 + h + 1, sx0 - h : sx0 + h + 1]
      yy, xx = np.mgrid[sy0 - h : sy0 + h + 1, sx0 - h : sx0 + h + 1]
      bg0 = float(np.nanmedian(cut))
      sig = np.where(np.isfinite(ecut) & (ecut > 0), ecut, 1.2)
      popt, _ = curve_fit(
          gauss2d,
          (xx, yy),
          cut.ravel(),
          p0=[np.nanmax(cut) - bg0, sx0, sy0, 0.75, 1.15, 0.35, bg0],
          sigma=sig.ravel(),
          absolute_sigma=True,
          bounds=(
              [0, sx0 - 4, sy0 - 4, 0.3, 0.3, -np.pi / 2, bg0 - 15],
              [np.inf, sx0 + 4, sy0 + 4, 4.0, 4.0, np.pi / 2, bg0 + 15],
          ),
          maxfev=10000,
      )
      sx, sy, th = popt[3], popt[4], popt[5]
      if sx > sy:
        sx, sy, th = sy, sx, th + np.pi / 2
      th = ((th + np.pi / 2) % np.pi) - np.pi / 2
      star_params.append((sx, sy, th))
    arr_s = np.array(star_params)
    psf_clean = tuple(float(np.median(arr_s[:, k])) for k in range(3))
    print(
        f"\nCorner-star PSF: {2.3548*psf_clean[0]:.2f} x {2.3548*psf_clean[1]:.2f} px,"
        f" theta = {np.rad2deg(psf_clean[2]):+.1f} deg"
    )

    # 2. M7 axis-swap-proof (rx, ry) ratios
    with fits.open(m7_path) as hdul:
      im, er, qu = (
          hdul[0].data.astype(float),
          hdul[1].data.astype(float),
          hdul[2].data,
      )
    med = np.nanmedian(im)
    sub = im - med
    std = 1.4826 * np.nanmedian(np.abs(sub))
    pm = (sub == maximum_filter(sub, size=17)) & (sub > 20 * std) & (sub < 3000)
    pm[:15, :] = pm[-15:, :] = pm[:, :15] = pm[:, -15:] = False
    ysm, xsm = np.where(pm)
    m7_rows = []
    for cx, cy in zip(xsm, ysm):
      cut = im[cy - 6 : cy + 7, cx - 6 : cx + 7]
      ecut = er[cy - 6 : cy + 7, cx - 6 : cx + 7]
      qcut = qu[cy - 6 : cy + 7, cx - 6 : cx + 7]
      if np.any(qcut[4:9, 4:9] != 0) or not np.all(np.isfinite(cut)):
        continue
      yy, xx = np.mgrid[cy - 6 : cy + 7, cx - 6 : cx + 7]
      ring = np.hypot(xx - cx, yy - cy) >= 4.5
      if np.nanmax(cut[ring] - med) > 10 * std:
        continue
      sig = np.where(np.isfinite(ecut) & (ecut > 0), ecut, std)
      bg0 = float(np.nanmedian(cut[ring]))
      try:
        popt, _ = curve_fit(
            gauss2d,
            (xx, yy),
            cut.ravel(),
            p0=[np.nanmax(cut) - bg0, cx, cy, 0.85, 1.05, 0.0, bg0],
            sigma=sig.ravel(),
            absolute_sigma=True,
            bounds=(
                [0, cx - 3, cy - 3, 0.3, 0.3, -np.pi / 4, bg0 - 20],
                [np.inf, cx + 3, cy + 3, 4.0, 4.0, np.pi / 4, bg0 + 20],
            ),
            maxfev=8000,
        )
      except Exception:
        continue
      _, fx, fy, sx, sy, _, _ = popt
      fg = 2.3548 * np.sqrt(sx * sy)
      if not (1.4 < fg < 3.6) or (max(sx, sy) / min(sx, sy) > 1.8):
        continue
      m7_rows.append(
          (np.hypot(fx - 511.5, fy - 511.5), 2.3548 * sx, 2.3548 * sy, fg)
      )
    m7_arr = np.array(m7_rows)
    inn, out = m7_arr[:, 0] < 280, m7_arr[:, 0] > 450
    rx = float(np.median(m7_arr[inn, 1]) / np.median(m7_arr[out, 1]))
    ry = float(np.median(m7_arr[inn, 2]) / np.median(m7_arr[out, 2]))
    rg = float(np.median(m7_arr[inn, 3]) / np.median(m7_arr[out, 3]))
    print(
        f"M7 ratios (n={len(m7_arr)}, in={np.sum(inn)}, out={np.sum(out)}):"
        f" rx={rx:.4f}, ry={ry:.4f}, geo={rg:.4f}"
    )

    # 3. Diameter fits
    d_grid = np.arange(0, 150, 5, dtype=float)
    print("\n=== Combined All-8-Frames Lommel-Seeliger Fits ===")
    for label, p_par in [
        ("Corner PSF (uncorrected)", psf_clean),
        ("Uniform M7 ratio", (psf_clean[0] * rg, psf_clean[1] * rg, psf_clean[2])),
        ("Refined (rx, ry) PSF", (psf_clean[0] * rx, psf_clean[1] * ry, psf_clean[2])),
    ]:
      pk = make_psf_kernel(*p_par)
      chi2_mat = np.zeros((len(frames), len(d_grid)))
      npix = 0
      for i, fr in enumerate(frames):
        prev = (fr["x_init"], fr["y_init"])
        for j, d in enumerate(d_grid):
          c2, prev, nv = fit_frame_safe(
              fr, build_template(d, fr, pk, "ls"), start_xy=prev
          )
          chi2_mat[i, j] = c2
        npix += nv
      summarize(d_grid, chi2_mat.sum(axis=0), npix - 33, label)
      if label.startswith("Refined"):
        print("\n=== By Date (Refined rx, ry PSF) ===")
        for dt in ["02-27", "03-01", "03-03", "03-05"]:
          idxs = [i for i, fr in enumerate(frames) if fr["date"] == dt]
          summarize(d_grid, chi2_mat[idxs].sum(axis=0), 2 * 225 - 9, dt)

    # 4. Leave-one-out star null controls
    print("\n=== Leave-One-Out Star Null Controls ===")
    d_ctrl = np.arange(0, 105, 5, dtype=float)
    pairs = [
        ("02-27 (865,967)", [0, 1]),
        ("03-01 (825,937)", [2, 3]),
        ("03-05 (946,231)", [4, 5]),
    ]
    for label, drop in pairs:
      keep = sorted(set(range(6)) - set(drop))
      pk_l = make_psf_kernel(*[float(np.median(arr_s[keep, k])) for k in range(3)])
      csum = np.zeros(len(d_ctrl))
      npix = 0
      for sidx in drop:
        fidx, sx0, sy0 = CLEAN_STARS[sidx]
        fr_s = load_frame(frames[fidx]["file"], float(sx0), float(sy0))
        prev = (float(sx0), float(sy0))
        for j, d in enumerate(d_ctrl):
          c2, prev, nv = fit_frame_safe(
              fr_s, build_template(d, fr_s, pk_l, "ls"), start_xy=prev
          )
          csum[j] += c2
        npix += nv
      summarize(d_ctrl, csum, max(1, npix - 9), f"Star {label}")

    # 5. Preliminary phase curve check
    alphas, vals, errs = [], [], []
    for fr in frames:
      h = 7
      cx, cy = int(round(fr["x_init"])), int(round(fr["y_init"]))
      yy, xx = np.mgrid[cy - h : cy + h + 1, cx - h : cx + h + 1]
      ring = np.hypot(xx - cx, yy - cy) >= 5.5
      bg = float(np.nanmedian(fr["cut"][ring]))
      ap = np.hypot(xx - fr["x_init"], yy - fr["y_init"]) <= 4.5
      flux = float(np.sum(fr["cut"][ap] - bg))
      ferr = float(np.sqrt(np.sum(fr["sigma"][ap] ** 2)))
      fac = (fr["rng"] ** 2) * (fr["r_au"] ** 2) / (fr["expt"] * fr["psolar"] * F_SUN_1AU)
      alphas.append(np.rad2deg(fr["phase"]))
      vals.append(flux * fac)
      errs.append(ferr * fac)
    alphas, vals, errs = np.array(alphas), np.array(vals), np.array(errs)
    v_red = 5.0 * np.log10(1329.0 / (2.0 * np.sqrt(vals)))
    v_err = (2.5 / np.log(10.0)) * (errs / vals)
    slope = float(np.polyfit(alphas, v_red, 1, w=1.0 / v_err)[0])
    popt_u, pcov_u = curve_fit(
        lambda a, H, G: H - 2.5 * np.log10(np.maximum(hg_phi(a, G), 1e-12)),
        alphas,
        v_red,
        p0=[9.5, 0.0],
        sigma=v_err,
        absolute_sigma=True,
    )
    print("\n=== Preliminary High-Phase Photometry (20.6°-90.7°) ===")
    print(f"  Linear slope: {slope:.4f} mag/deg")
    print(
        f"  Uncapped HG:  G = {popt_u[1]:+.3f} ± {np.sqrt(pcov_u[1,1]):.3f},"
        f" H = {popt_u[0]:.2f} ± {np.sqrt(pcov_u[0,0]):.2f} mag"
    )


if __name__ == "__main__":
  main()
