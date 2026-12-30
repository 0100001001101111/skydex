#!/usr/bin/env python3
"""Reproduce mass-function bounds, RV-conjunction eclipse test (dip0), harmonic ratio,
4-yr phase drift, and achromatic color verification for all 4 eclipse-free ellipsoidal candidates."""
import pathlib
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent


def solve_m2_min(fm: float, m1: float) -> float:
    m = max(1.0, fm)
    for _ in range(100):
        m = (fm * (m1 + m) ** 2) ** (1.0 / 3.0)
    return m


def fit_conjunction_audit(ph: np.ndarray, y: np.ndarray, t: np.ndarray) -> dict:
    d0 = np.abs(((ph + 0.5) % 1.0) - 0.5)
    d5 = np.abs(ph - 0.5)
    oos = (d0 > 0.08) & (d5 > 0.08)
    X = np.column_stack([np.ones_like(ph), np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph), np.cos(4 * np.pi * ph), np.sin(4 * np.pi * ph)])
    p_oos = np.linalg.lstsq(X[oos], y[oos], rcond=None)[0]
    res = y - X @ p_oos
    A1 = float(np.hypot(p_oos[1], p_oos[2]))
    A2 = float(np.hypot(p_oos[3], p_oos[4]))
    cos2 = float(p_oos[3] / max(A2, 1e-5))
    in0, in5 = d0 < 0.06, d5 < 0.06
    quad = ((ph > 0.18) & (ph < 0.32)) | ((ph > 0.68) & (ph < 0.82))
    dip0 = float(np.median(res[in0])) if in0.sum() >= 2 else np.nan
    dG0 = float(np.median(y[in0]) - np.median(y[quad])) if (in0.sum() >= 2 and quad.sum() >= 3) else np.nan
    dG5 = float(np.median(y[in5]) - np.median(y[quad])) if (in5.sum() >= 2 and quad.sum() >= 3) else np.nan
    tm = np.median(t)
    p1 = np.linalg.lstsq(X[t <= tm], y[t <= tm], rcond=None)[0]
    p2 = np.linalg.lstsq(X[t > tm], y[t > tm], rcond=None)[0]
    drift = float((((np.degrees(np.arctan2(p2[4], p2[3])) - np.degrees(np.arctan2(p1[4], p1[3]))) + 180.0) % 360.0) - 180.0) / 2.0
    return {"A2": A2, "A2_A1": A2 / max(A1, 1e-5), "cos2": cos2, "dip0_oos": dip0, "dG0": dG0, "dG5": dG5, "drift_deg": drift}


def main() -> None:
    cat = pd.read_csv(HERE / "catalog.csv")
    ep = pd.read_csv(HERE / "gaia_ep_four_targets.csv")
    print("=== 1. GAIA DR4 EPOCH-PHOTOMETRY RV-CONJUNCTION AUDIT (4 ECLIPSE-FREE TARGETS) ===")
    for _, r in cat.iterrows():
        sid = int(r["source_id"])
        m2_04 = solve_m2_min(float(r["fM_msun"]), 0.4)
        sub = ep[ep["source_id"] == sid]
        st = fit_conjunction_audit(sub["phase_rv_conj"].to_numpy(), sub["dG_mag"].to_numpy(), sub["btjd"].to_numpy())
        print(
            f"  Gaia DR4 {sid} ({r['tic']}): P={r['period_d']:.3f} d, f(M)={r['fM_msun']:.3f}, "
            f"m2(0.4)={m2_04:.2f} / Gaia={r['m2_min_gaia_msun']:.2f} Msun | "
            f"A2/A1={st['A2_A1']:.1f}x, cos2={st['cos2']:+.2f}, dip0(comp hidden)={st['dip0_oos']:+.3f} mag, "
            f"dG0/dG5={st['dG0']:+.3f}/{st['dG5']:+.3f}, drift={st['drift_deg']:+.1f} deg"
        )

    print("\n=== 2. LEAD TARGET 2009208966914852096: 6.75-YR IRSA ZTF g/r AUDIT ===")
    ztf = pd.read_csv(HERE / "ztf_2009208966914852096_irsa.csv")
    rng = np.random.default_rng(42)
    for filt in ("zg", "zr"):
        sub = ztf[ztf["filtercode"] == filt].copy()
        med = float(np.median(sub["mag"]))
        sub = sub[np.abs(sub["mag"] - med) < 0.40]
        ph = sub["phase_rv_conj"].to_numpy()
        y = sub["mag"].to_numpy() - float(np.median(sub["mag"]))
        t = sub["btjd"].to_numpy()
        st = fit_conjunction_audit(ph, y, t)
        X = np.column_stack([np.ones_like(ph), np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph), np.cos(4 * np.pi * ph), np.sin(4 * np.pi * ph)])
        null_a2 = [np.hypot(*np.linalg.lstsq(X, rng.permutation(y), rcond=None)[0][3:5]) for _ in range(500)]
        p_val = float(np.mean(np.array(null_a2) >= st["A2"]))
        print(
            f"  ZTF-{filt} (N={len(y)}): A2={st['A2']:.4f}, A2/A1={st['A2_A1']:.1f}x, cos2={st['cos2']:+.2f}, "
            f"dip0(comp hidden)={st['dip0_oos']:+.4f} mag, drift={st['drift_deg']:+.2f} deg, p_shuffle={p_val:.3f}"
        )


if __name__ == "__main__":
    main()
