#!/usr/bin/env python3
"""
Verification script for SkyDex finding gaia-dr4-5952322268527918208-microlensing.

Checks internal consistency across the primary joint 7-band parallax fit receipt,
the zero-shared-code independent recount receipt, the prior-art audit receipt,
and the 7-band binned light curve table.
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    summary = json.loads((HERE / "EXH14_SUMMARY.json").read_text())
    jf = json.loads((HERE / "EXH14_JOINT_FIT_RESULTS.json").read_text())
    rec = json.loads((HERE / "EXH14_INDEPENDENT_RECOUNT.json").read_text())
    pa = json.loads((HERE / "02_prior_art_and_crowding.json").read_text())

    best_bic = jf["joint_models"]["parallax_l2_u0neg_gaia_unblended"]
    best_chi2 = jf["joint_models"]["parallax_l2_u0neg_free_blend"]
    p_bic = best_bic["params"]
    p_chi2 = best_chi2["params"]

    # Load binned 7-band light curve
    lc_rows = list(csv.DictReader((HERE / "lightcurve_7band_binned.csv").open()))
    series_counts = {}
    for r in lc_rows:
        series_counts[r["series"]] = series_counts.get(r["series"], 0) + 1

    checks = {
        "source_id_exact": summary["target"]["gaia_dr4_source_id"] == "5952322268527918208",
        "gaia_vari_classifier_99p98": abs(summary["target"]["gaia_vari_classifier_multiclass_pct"] - 99.98) < 1e-3,
        "gaia_vari_microlensing_omitted": summary["target"]["gaia_vari_microlensing_rows"] == 0,
        "clean_epochs_4251": best_bic["n_pts"] == 4251,
        "t0_peak_2018_07_12": p_bic["t0_utc"].startswith("2018-07-12"),
        "tE_unblended_241p5d": abs(p_bic["tE_days"] - 241.51) < 0.05,
        "tE_free_blend_290p7d": abs(p_chi2["tE_days"] - 290.75) < 0.05,
        "piE_range_0p62_0p65": 0.62 <= p_bic["pi_E"] <= 0.63 and 0.65 <= p_chi2["pi_E"] <= 0.66,
        "heldout_core_rmse_0p0843": abs(summary["heldout_peak_cv"]["core_parallax_rmse_chi2"][0] - 0.0843) < 1e-4,
        "blind_ir_leakage_test_passed": summary["achromaticity_and_truly_blind_ir"]["blind_ir_leakage_mutation_test_passed"] is True,
        "astrometry_worst_loyo_ul_0p3215": abs(summary["honest_astrometry_u0neg"]["worst_loyo_95_ul_mass_Msun"] - 0.3215) < 1e-4,
        "independent_recount_10_of_10_pass": rec["verdict"] == "PASS_INDEPENDENT_RECOUNT" and all(rec["verification_checks"].values()),
        "prior_art_external_zero": summary["prior_art_summary"]["prior_art_hits_total"] == 0,
        "binned_lightcurve_all_telescopes": all(
            series_counts.get(k, 0) > 0
            for k in ["Parallax_L2_PSPL_model", "Gaia_G", "ASASSN_V", "ASASSN_g", "NEOWISE_W1", "NEOWISE_W2"]
        ),
    }

    print("Gaia DR4 5952322268527918208 — SkyDex Metric Verification")
    print(f"  Peak t0 (unblended): {p_bic['t0_utc']} (MJD {p_bic['t0_mjd']:.4f})")
    print(f"  t_E: {p_bic['tE_days']:.2f} d (unblended) / {p_chi2['tE_days']:.2f} d (free-blend)")
    print(f"  pi_E: {p_bic['pi_E']:.4f} (unblended) / {p_chi2['pi_E']:.4f} (free-blend)")
    print(f"  Blind optical->IR Aug 2018: pred={summary['achromaticity_and_truly_blind_ir']['truly_blind_optical_only_pred_W1_aug2018']:.4f}x "
          f"vs obs W1={summary['achromaticity_and_truly_blind_ir']['observed_W1_aug2018']:.4f}x, "
          f"W2={summary['achromaticity_and_truly_blind_ir']['observed_W2_aug2018']:.4f}x")
    print(f"  Astrometry worst LOYO 95% UL: theta_E < {summary['honest_astrometry_u0neg']['worst_loyo_95_ul_theta_E_mas']:.3f} mas "
          f"(M_L < {summary['honest_astrometry_u0neg']['worst_loyo_95_ul_mass_Msun']:.4f} M_sun)")
    print(f"  Independent recount: {rec['verdict']} ({sum(rec['verification_checks'].values())}/{len(rec['verification_checks'])})")
    print(f"  Binned LC series counts: {series_counts}")

    passed = sum(checks.values())
    total = len(checks)
    print(f"Checks passed: {passed}/{total}")
    if passed != total:
        failed = [k for k, v in checks.items() if not v]
        print(f"FAILED CHECKS: {failed}", file=sys.stderr)
        return 1
    print("ALL VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
