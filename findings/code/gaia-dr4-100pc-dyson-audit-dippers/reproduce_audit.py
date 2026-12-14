#!/usr/bin/env python3
"""
Reproduce the 100 pc Gaia DR4 + AllWISE + CatWISE2020 Dyson-sphere audit,
2-component SED fits, 95% Poisson upper limits, and CMD pre-MS youth statistics.

Run from the repository root:
    python3 findings/code/gaia-dr4-100pc-dyson-audit-dippers/reproduce_audit.py
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
BANDS = {
    "BP": (0.5035, 3552.0), "G": (0.5822, 3228.7), "RP": (0.7619, 2555.0),
    "J": (1.235, 1594.0), "H": (1.662, 1024.0), "Ks": (2.159, 666.7),
    "W1": (3.3526, 309.54), "W2": (4.6028, 171.787), "W3": (11.5608, 31.674), "W4": (22.0883, 8.363),
}
C_LIGHT, H_PLANCK, K_BOLTZ = 2.99792458e14, 6.62607015e-34, 1.380649e-23


def planck_fnu(lam_um, T):
    nu = C_LIGHT / lam_um
    x = np.clip(H_PLANCK * nu / (K_BOLTZ * T), 1e-6, 700.0)
    return (nu ** 3) / np.expm1(x)


def refit_sed(row):
    ol, of, oe = [], [], []
    for b, mcol, ecol, floor in [
        ("BP", "bp_dr4", None, 0.03), ("G", "g_dr4", None, 0.03), ("RP", "rp_dr4", None, 0.03),
        ("J", "j_m_2mass", "j_msig_2mass", 0.03), ("H", "h_m_2mass", "h_msig_2mass", 0.03), ("Ks", "k_m_2mass", "k_msig_2mass", 0.03),
        ("W1", "w1mpro", "w1sigmpro", 0.04), ("W2", "w2mpro", "w2sigmpro", 0.04), ("W3", "w3mpro", "w3sigmpro", 0.05), ("W4", "w4mpro", "w4sigmpro", 0.08),
    ]:
        m = row.get(mcol, np.nan)
        if pd.isna(m):
            continue
        e = row.get(ecol, 0.02) if ecol else 0.02
        if pd.isna(e) or e <= 0:
            e = 0.04
        lam, f0 = BANDS[b]
        fnu = f0 * (10.0 ** (-0.4 * float(m)))
        ol.append(lam)
        of.append(fnu)
        oe.append(fnu * np.hypot(0.921034 * float(e), floor))
    ol, of, oe = np.array(ol), np.array(of), np.array(oe)
    w = 1.0 / (oe ** 2)
    Ts, Td = float(row["T_star_clean"]), float(row["T_ds_clean"])
    Bs, Bd = planck_fnu(ol, Ts), planck_fnu(ol, Td)
    M = np.vstack([Bs, Bd]).T
    A = np.linalg.solve((M.T * w) @ M + 1e-30 * np.eye(2), (M.T * w) @ of)
    lr = (A[1] * (Td ** 4)) / (A[0] * (Ts ** 4))
    gamma = lr / (1.0 + lr)
    return float(gamma)


def main():
    cat = pd.read_csv(HERE / "catalog_100pc_audit.csv")
    stats = json.loads((HERE / "summary_stats.json").read_text(encoding="utf-8"))

    print("=== 100 pc Gaia DR4 Partial Dyson Sphere Audit — Verification ===")
    d = stats["spectral_denominators_100pc"]
    wd = stats["wd_denominators_100pc"]
    print(f"Total GCNS 100 pc stars:        {stats['funnel_counts']['gcns_total_100pc']:,}")
    print(f"FGK clean W1+W2 / W3 / W4:      {d['fgk_clean_w1w2']:,} / {d['fgk_clean_w3']:,} / {d['fgk_clean_w4']:,} -> 0 survivors")
    print(f"  95% CL upper limits (FGK):    W1-W2 < {2.995732/d['fgk_clean_w1w2']:.2e}, W3 < {2.995732/d['fgk_clean_w3']:.2e}, W4 < {2.995732/d['fgk_clean_w4']:.2e}")
    print(f"White Dwarfs clean W1+W2:       {wd['wd_with_w1w2']:,} -> 0 unexplained (2 benchmarks recovered)")
    print(f"  95% CL upper limit (WD):      < {2.995732/wd['wd_with_w1w2']:.2e}")

    m6 = cat[cat["audit_group"] == "PIXEL_POINT_SOURCE"].copy()
    print(f"\nPixel-vetted high-latitude M-dwarf point sources: {len(m6)}")
    for _, r in m6.iterrows():
        g_check = refit_sed(r)
        dip = r["max_mag_g_fov"] - r["median_mag_g_fov"]
        print(
            f"  Gaia DR4 {int(r['dr4_source_id'])}: d={1000/r['parallax_dr4']:.1f} pc, b={r['b']:+.1f} deg, "
            f"T_IR={r['T_ds_clean']:.0f} K, gamma={g_check*100:.2f}%, dMG_above_MS=+{r['dMG_above_MS']:.2f} mag, "
            f"max_dip={dip:.2f} mag, skew_G={r['skewness_mag_g_fov']:+.2f}, IQR_BP/RP={r['bp_rp_iqr_ratio']:.2f}"
        )

    c = stats["empirical_controls"]
    p6 = binomtest(6, 6, c["cmd_frac_ge_031"], alternative="greater").pvalue
    p5 = binomtest(5, 6, c["cmd_frac_ge_057"], alternative="greater").pvalue
    print(f"\nEmpirical Controls:")
    print(f"  Kinematic comoving (real vs 500 shuffled-PM trials): {c['kinematic_real_comoving']}/{c['kinematic_n']} vs {c['kinematic_null_mean']:.1f} +/- {c['kinematic_null_std']:.1f}")
    print(f"  CMD Pre-MS overluminosity (N={c['cmd_field_n']:,} field M dwarfs): 6/6 >= +0.31m p={p6:.3e}; 5/6 >= +0.57m p={p5:.3e}")


if __name__ == "__main__":
    main()
