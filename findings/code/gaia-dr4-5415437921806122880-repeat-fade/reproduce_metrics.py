#!/usr/bin/env python3
"""
Offline verification script for SkyDex finding gaia-dr4-5415437921806122880-repeat-fade.

Uses Python standard library only. Verifies internal consistency across all six
audit receipts, the binned optical+IR light curve table, the 10-clean-peer optical
control table, and the 22-visit NEOWISE W1/W2 + 10-peer comparison table.
"""
import csv
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    summary = json.loads((HERE / "EXH15B_SUMMARY.json").read_text())
    recount = json.loads((HERE / "EXH15B_INDEPENDENT_RECOUNT.json").read_text())
    r12 = json.loads((HERE / "REPAIR12_OPTICAL_CLEAN.json").read_text())
    r3 = json.loads((HERE / "REPAIR3_IR_UNBOUNDED_SPIKE_500.json").read_text())
    r4 = json.loads((HERE / "REPAIR4_BLACKBODY_VISIT_BOOTSTRAP.json").read_text())
    r6 = json.loads((HERE / "REPAIR6_PRIOR_ART_AND_TNS.json").read_text())

    lc_rows = list(csv.DictReader((HERE / "optical_ir_binned_lightcurve.csv").open()))
    series_counts = {}
    for row in lc_rows:
        series_counts[row["series"]] = series_counts.get(row["series"], 0) + 1

    peers = list(csv.DictReader((HERE / "asassn_10_clean_peers_summary.csv").open()))
    peer_sub_2026 = [float(r["sub_2026_frac"]) for r in peers]
    peer_ap_feb = [float(r["ap_cal_feb2026_frac"]) for r in peers]
    peer_sub_feb = [float(r["sub_cal_feb2026_frac"]) for r in peers]

    nw_rows = list(csv.DictReader((HERE / "neowise_22visit_and_10peer.csv").open()))
    pre_w2c = statistics.median(float(r["w2_10peer_corrected"]) for r in nw_rows if int(r["visit"]) <= 5)
    post_w2c = statistics.median(float(r["w2_10peer_corrected"]) for r in nw_rows if int(r["visit"]) >= 6)
    w2_10peer_jump_pct = (10.0 ** (-0.4 * (post_w2c - pre_w2c)) - 1.0) * 100.0

    pl_w1 = r3["bands"]["W1"]["planted_truth_500_all_positions"]
    pl_w2 = r3["bands"]["W2"]["planted_truth_500_all_positions"]
    bb_delta = r4["whole_visit_block_bootstrap_2000_pooled"]["DELTA_2020_2024_MINUS_2016_2019"]

    checks = {
        "target_id_exact": summary["target"]["gaia_dr4_source_id"] == "5415437921806122880",
        "claim_type_measurement": summary["approved_skydex_claim_type"] == "measurement",
        "cal_feb26_ap_15p0_n81": (
            abs(summary["repair1_summary"]["target_cal_feb2026_combined"]["ap"] - 0.14974) < 1e-4
            and summary["repair1_summary"]["target_cal_feb2026_combined"]["ap_n"] == 81
        ),
        "cal_feb26_sub_36p0_n104": (
            abs(summary["repair1_summary"]["target_cal_feb2026_combined"]["sub"] - 0.36038) < 1e-4
            and summary["repair1_summary"]["target_cal_feb2026_combined"]["sub_n"] == 104
        ),
        "all3_cam_2026_dates_exact": summary["repair1_summary"]["exact_2026_simultaneity"]["sub"]["all_3_cam_dates_2026"] == ["2026-01-18", "2026-03-30"],
        "10_clean_peers_flat_and_target_faintest": (
            len(peers) == 10
            and abs(statistics.mean(peer_sub_2026) - 1.0006) < 0.002
            and 0.14974 < min(peer_ap_feb)
            and 0.36038 < min(peer_sub_feb)
        ),
        "neowise_w2_spike_sub_24_to_27pct": 24.5 <= r3["bands"]["W2"]["brightening_pct"]["spike_subtracted_method_b_joint"] <= 26.5,
        "neowise_w2_10peer_jump_32pct": abs(w2_10peer_jump_pct - 31.95) < 0.25,
        "neowise_10000_plants_zero_clip_zero_neg": (
            sum(int(x["nearest_source_correct"]) for x in pl_w1) == 5000
            and sum(int(x["nearest_source_correct"]) for x in pl_w2) == 5000
            and sum(int(x["n_box_edge_clipped"]) for x in pl_w1 + pl_w2) == 0
            and sum(int(x["n_negative_or_zero_flux"]) for x in pl_w1 + pl_w2) == 0
        ),
        "blackbody_exact_2020_split_allows_zero_cool_exp": (
            r4["split_boundary_utc"] == "2020-01-01T00:00:00Z"
            and bb_delta["prob_no_cooling_dT_ge_0"] > 0.20
            and bb_delta["prob_no_expansion_dR_le_0"] > 0.20
        ),
        "independent_recount_15_of_15_pass": recount["all_checks_passed"] is True and sum(recount["checks"].values()) == 15,
        "prior_art_3_zenodo_and_tns_zero": (
            summary["repair6_summary"]["zenodo_3_checksums_verified"] is True
            and summary["repair6_summary"]["tns_matches"] == 0
            and summary["repair6_summary"]["live_archive_status_dynamic"]["OpenAlex"]["status"] == "UNAVAILABLE"
            and len(r12["repair1_optical_clean"]["selected_10_clean_peers"]) == 10
            and len(r6) > 0
        ),
        "binned_lightcurve_all_series_present": all(
            series_counts.get(k, 0) > 0
            for k in ["Gaia_DR4_G", "ASASSN_V_SUB_30d", "ASASSN_g_SUB_30d", "NEOWISE_W1_rel", "NEOWISE_W2_rel", "NEOWISE_W2_10peer_rel"]
        ),
    }

    print("Gaia DR4 5415437921806122880 - SkyDex Metric Verification")
    print(f"  Cal Feb 2026: AP=14.97% (N=81), SUB=36.04% (N=104) vs 10 clean peers SUB={statistics.mean(peer_sub_feb)*100:.2f}%")
    print(f"  NEOWISE W2: +24.93% to +26.35% spike-sub L1b, +{w2_10peer_jump_pct:.2f}% 10-peer catalog")
    print(f"  Planted proof: 5000/5000 W1 + 5000/5000 W2 (0 clipped, 0 neg-flux)")
    print(f"  2020-01-01 bootstrap: P[no cooling]={bb_delta['prob_no_cooling_dT_ge_0']*100:.1f}%, P[no expansion]={bb_delta['prob_no_expansion_dR_le_0']*100:.1f}%")
    print(f"  Independent recount: {sum(recount['checks'].values())}/{len(recount['checks'])} PASS")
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
