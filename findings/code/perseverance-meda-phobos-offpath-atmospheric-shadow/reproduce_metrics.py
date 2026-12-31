#!/usr/bin/env python3
"""Minimal verification script for Perseverance MEDA off-path Phobos shadow detection.

Full raw NASA PDS4 byte-range slice verification (with 14/14 mutation checks):
  Repo:     https://github.com/0100001001101111/aletheia-mars-phobos-offpath-shadow
  Flywheel: https://flywheel.paradigma.inc/n/wispy-resonance-8588
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binom_sf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def main() -> None:
    doc = json.loads((HERE / "meda_offpath_summary.json").read_text(encoding="utf-8"))
    sols = doc["arm_b_primary_blind_sols"]
    n_total = len(sols)
    n_order = sum(1 for s in sols if s["obs_dt_s"] >= 6.0 and s["top7_dip_pct"] < 0.30)
    n_strict = sum(
        1
        for s in sols
        if s["clean_shoulder"] and s["top7_dip_pct"] < 0.30 and s["lead_dip_pct"] >= 0.70 and s["trail_dip_pct"] >= 0.70 and s["obs_dt_s"] >= 6.0
    )
    ctrl = doc["controls"]
    p_ul95 = 1.0 - (0.05 ** (1.0 / ctrl["proposer_quiet_rover_windows"]))
    p_binom = binom_sf(n_strict, n_total, p_ul95)
    assert n_order == 5, f"Expected 5/5 predicted order, got {n_order}"
    assert n_strict == 2, f"Expected 2/5 strict detections, got {n_strict}"
    assert ctrl["matched_stationary_controls_fa"] == 0
    assert ctrl["claude_pattern_specific_fa"] == 0
    print(json.dumps({
        "n_blind_primary": n_total,
        "n_predicted_order": n_order,
        "n_strict_0p7pct": n_strict,
        "controls_fa": f"{ctrl['matched_stationary_controls_fa']}/{ctrl['matched_stationary_controls_total']}",
        "quiet_rover_proposer": f"{ctrl['proposer_quiet_rover_fa']}/{ctrl['proposer_quiet_rover_windows']}",
        "quiet_rover_claude_pattern": f"{ctrl['claude_pattern_specific_fa']}/{ctrl['claude_pattern_specific_windows']}",
        "ambient_p_ul95": round(p_ul95, 9),
        "binomial_p": float(f"{p_binom:.4e}"),
        "github_repo": doc["repository_url"],
        "flywheel_node": doc["flywheel_node_url"],
    }, indent=2))


if __name__ == "__main__":
    main()
