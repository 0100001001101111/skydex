#!/usr/bin/env python3
"""Zero-network verification for the stellar-rotation refutation of HIP 48714 b (GJ 373).

Reproduces from attached CARMENES DR1 (71 epochs) and Keck/HIRES CLS (25 epochs) CSVs
using only Python stdlib + NumPy:
  1. Official CARMENES AVC flat slope vs uncorrected RVC nightly zero-point (NZP) drift.
  2. Lomb-Scargle 17.75-17.76 d stellar rotation peaks in H-alpha and Ca IRT 1/2/3.
  3. Strong line-shape anti-correlation r(AVC, CCF_BIS) = -0.485.
  4. Exact FF' quadrature phase lag Delta_phi(AVC - H-alpha) ~ -90 deg.
  5. Season-to-season phase drift across 2016-2018 at P = 17.818 d.
  6. Flat 14-yr post-2004 Keck/HIRES velocity baseline.
"""
from __future__ import annotations

import csv
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def ml_linear_slope(t_yr: np.ndarray, y: np.ndarray, e: np.ndarray):
    tc = t_yr - np.mean(t_yr)
    X = np.column_stack([np.ones_like(tc), tc])
    best = None
    for j in np.linspace(0.0, 20.0, 401):
        var = e * e + j * j
        w = 1.0 / var
        A = (X.T * w) @ X
        b = np.linalg.solve(A, (X.T * w) @ y)
        r = y - X @ b
        ll = -0.5 * float(np.sum(r * r / var + np.log(2.0 * math.pi * var)))
        if best is None or ll > best[0]:
            cov = np.linalg.inv(A)
            best = (ll, float(b[1]), math.sqrt(float(cov[1, 1])), float(j))
    return best


def ls_peak(t: np.ndarray, y: np.ndarray, p_min: float = 2.0, p_max: float = 120.0, n_grid: int = 8000):
    yc = y - np.mean(y)
    yy = float(np.sum(yc * yc))
    freqs = np.linspace(1.0 / p_max, 1.0 / p_min, n_grid)
    best_p, best_pow = 0.0, -1.0
    tc = t - np.mean(t)
    for f in freqs:
        ang = 2.0 * math.pi * f * tc
        X = np.column_stack([np.ones_like(tc), np.cos(ang), np.sin(ang)])
        b = np.linalg.lstsq(X, yc, rcond=None)[0]
        r = yc - X @ b
        pw = 1.0 - float(np.sum(r * r)) / yy
        if pw > best_pow:
            best_pow = pw
            best_p = 1.0 / float(f)
    return best_p, best_pow


def fit_sine_phase(t: np.ndarray, y: np.ndarray, period: float):
    ang = 2.0 * math.pi * (t - t[0]) / period
    X = np.column_stack([np.ones_like(t), np.cos(ang), np.sin(ang)])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    r = y - X @ b
    s2 = float(np.sum(r * r)) / max(1, len(t) - 3)
    cov = s2 * np.linalg.inv(X.T @ X)
    c, s = float(b[1]), float(b[2])
    amp = math.hypot(c, s)
    # y = a + amp * cos(ang - phi) => phi = atan2(s, c)
    phi = math.atan2(s, c)
    grad = np.array([-s / (amp * amp), c / (amp * amp)])
    phi_err = math.sqrt(float(grad @ cov[1:3, 1:3] @ grad))
    return amp, math.degrees(phi), math.degrees(phi_err), float(np.std(r))


def wrap_deg(d: float) -> float:
    return (d + 180.0) % 360.0 - 180.0


def main() -> None:
    bjd, avc, e_avc, rvc, e_rvc = [], [], [], [], []
    ha, c1, c2, c3, bis, fwhm = [], [], [], [], [], []
    with open(HERE / "carmenes_dr1_gj373.csv") as f:
        for row in csv.DictReader(f):
            bjd.append(float(row["bjd"]))
            avc.append(float(row["avc_ms"]))
            e_avc.append(float(row["e_avc_ms"]))
            rvc.append(float(row["rvc_ms"]))
            e_rvc.append(float(row["e_rvc_ms"]))
            ha.append(float(row["halpha"]))
            c1.append(float(row["cairt1"]))
            c2.append(float(row["cairt2"]))
            c3.append(float(row["cairt3"]))
            bis.append(float(row["ccf_bis"]))
            fwhm.append(float(row["ccf_fwhm"]))

    bjd = np.array(bjd)
    yr = 2016.0 + (bjd - 2457388.5) / 365.25
    avc, e_avc = np.array(avc), np.array(e_avc)
    rvc, e_rvc = np.array(rvc), np.array(e_rvc)
    ha, c1, c2, c3 = np.array(ha), np.array(c1), np.array(c2), np.array(c3)
    bis, fwhm = np.array(bis), np.array(fwhm)

    # 1. AVC vs RVC slopes and NZP drift
    _, s_avc, se_avc, j_avc = ml_linear_slope(yr, avc, e_avc)
    _, s_rvc, se_rvc, j_rvc = ml_linear_slope(yr, rvc, e_rvc)
    nzp = avc - rvc
    tc = yr - np.mean(yr)
    Xlin = np.column_stack([np.ones_like(tc), tc])
    b_nzp = np.linalg.lstsq(Xlin, nzp, rcond=None)[0]
    r_nzp = nzp - Xlin @ b_nzp
    se_nzp = math.sqrt((float(np.sum(r_nzp * r_nzp)) / (len(yr) - 2)) * float(np.linalg.inv(Xlin.T @ Xlin)[1, 1]))

    # 2. Lomb-Scargle periodograms
    p_ha, pw_ha = ls_peak(bjd, ha)
    p_c1, pw_c1 = ls_peak(bjd, c1)
    p_c2, pw_c2 = ls_peak(bjd, c2)
    p_c3, pw_c3 = ls_peak(bjd, c3)
    p_fw, pw_fw = ls_peak(bjd, fwhm)
    p_rv, pw_rv = ls_peak(bjd, avc)

    # 3. Pearson r(AVC, CCF_BIS)
    r_bis = float(np.corrcoef(avc, bis)[0, 1])
    t_bis = r_bis * math.sqrt((len(avc) - 2) / (1.0 - r_bis * r_bis))

    # 4. FF' quadrature phase lag at rotation period (P = 17.73 d)
    _, phi_avc, _, _ = fit_sine_phase(bjd, avc, 17.73)
    _, phi_ha, _, _ = fit_sine_phase(bjd, ha, 17.73)
    dphi_ff = wrap_deg(phi_avc - phi_ha)

    # 5. Season-to-season phase drift at Feng+2020 P = 17.818 d
    gaps = np.diff(bjd)
    seasons = np.zeros(len(bjd), dtype=int)
    sid = 0
    for i, g in enumerate(gaps):
        if g > 60.0:
            sid += 1
        seasons[i + 1] = sid
    season_res = []
    t0_ref = bjd[0]
    for s in sorted(set(seasons)):
        m = seasons == s
        ang = 2.0 * math.pi * (bjd[m] - t0_ref) / 17.818
        Xs = np.column_stack([np.ones(m.sum()), np.cos(ang), np.sin(ang)])
        bs = np.linalg.lstsq(Xs, avc[m], rcond=None)[0]
        rs = avc[m] - Xs @ bs
        s2 = float(np.sum(rs * rs)) / max(1, int(m.sum()) - 3)
        cov = s2 * np.linalg.inv(Xs.T @ Xs)
        c, sn = float(bs[1]), float(bs[2])
        amp = math.hypot(c, sn)
        phi_deg = math.degrees(math.atan2(sn, c)) % 360.0
        grad = np.array([-sn / (amp * amp), c / (amp * amp)])
        perr = math.degrees(math.sqrt(float(grad @ cov[1:3, 1:3] @ grad)))
        season_res.append((int(s), int(m.sum()), amp, phi_deg, perr, float(np.std(rs))))
    drift_deg = wrap_deg(season_res[-1][3] - season_res[0][3])
    drift_err = math.hypot(season_res[0][4], season_res[-1][4])
    drift_sig = abs(drift_deg) / drift_err

    # 6. Keck/HIRES post-2004 baseline
    h_jd, h_rv, h_err, h_tel = [], [], [], []
    with open(HERE / "hires_cls_gj373.csv") as f:
        for row in csv.DictReader(f):
            h_jd.append(float(row["jd"]))
            h_rv.append(float(row["rv_ms"]))
            h_err.append(float(row["rv_err_ms"]))
            h_tel.append(row["tel"])
    h_yr = 2000.0 + (np.array(h_jd) - 2451544.5) / 365.25
    h_rv, h_err = np.array(h_rv), np.array(h_err)
    mj = np.array([t == "j" for t in h_tel])
    _, s_hj, se_hj, _ = ml_linear_slope(h_yr[mj], h_rv[mj], h_err[mj])

    print("HIP 48714 b (GJ 373 / Karmn J09561+627) — Offline Verification")
    print("=" * 76)
    print(f"CARMENES DR1      : N={len(bjd)} ({yr.min():.2f}-{yr.max():.2f}, span={yr.max()-yr.min():.2f} yr)")
    print(f"Official AVC slope: {s_avc:+.3f}+/-{se_avc:.3f} m/s/yr ({s_avc/se_avc:+.2f}s, jit={j_avc:.2f} m/s)")
    print(f"Raw RVC slope     : {s_rvc:+.3f}+/-{se_rvc:.3f} m/s/yr ({s_rvc/se_rvc:+.2f}s) | NZP drift={b_nzp[1]:+.3f}+/-{se_nzp:.3f} m/s/yr ({b_nzp[1]/se_nzp:+.2f}s)")
    print(f"Chromospheric LS  : H-alpha={p_ha:.3f} d (R2={pw_ha:.3f}) | CaIRT1/2/3={p_c1:.3f}/{p_c2:.3f}/{p_c3:.3f} d")
    print(f"Line/RV alias LS  : CCF_FWHM={p_fw:.3f} d (R2={pw_fw:.3f}) | AVC={p_rv:.3f} d (R2={pw_rv:.3f})")
    print(f"Line-shape corr   : r(AVC, CCF_BIS)={r_bis:+.3f} (t={t_bis:+.2f}, dof={len(avc)-2})")
    print(f"FF' quadrature lag: Delta_phi(AVC - H-alpha) = {dphi_ff:+.1f} deg (theory = -90.0 deg)")
    print(f"17.818d phase     : S0={season_res[0][3]:.1f} deg -> S1={season_res[1][3]:.1f} -> S2={season_res[2][3]:.1f} (drift={drift_deg:+.1f}+/-{drift_err:.1f} deg, {drift_sig:.1f}s)")
    print(f"HIRES post-2004   : N={int(mj.sum())} ({h_yr[mj].min():.2f}-{h_yr[mj].max():.2f}), slope={s_hj:+.3f}+/-{se_hj:.3f} m/s/yr ({s_hj/se_hj:+.2f}s)")
    print("=" * 76)

    assert len(bjd) == 71
    assert abs(s_avc / se_avc) < 1.5
    assert abs(b_nzp[1] / se_nzp) > 4.0
    assert 17.65 < p_ha < 17.85 and pw_ha > 0.55
    assert 17.65 < p_c2 < 17.85 and pw_c2 > 0.45
    assert r_bis < -0.45
    assert abs(dphi_ff - (-90.0)) < 5.0
    assert drift_sig > 3.5
    assert abs(s_hj / se_hj) < 1.6
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
