#!/usr/bin/env python3
"""Minimal verification script for Perseverance MEDA Deimos directional shadow tracking.

Full raw NASA PDS4 byte-range slice verification, frozen plans, and independent audits:
  Repo:     https://github.com/0100001001101111/aletheia-mars-deimos-shadow-tracking
  Flywheel: https://flywheel.paradigma.inc/n/cool-base-4705
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binom_sf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def main() -> None:
    doc = json.loads((HERE / "deimos_shadow_summary.json").read_text(encoding="utf-8"))
    sols = doc["blind_sols"]
    n_total = len(sols)
    n_order = sum(1 for s in sols if s["obs_dt_xcorr_s"] > 0 and s["cm_sub_fwd_minus_rev"] > 0)
    n_strict = sum(1 for s in sols if s["strict_gate_pass"])
    ca = doc["controls_and_audits"]
    p_binom = binom_sf(n_strict, n_total, ca["ambient_p_ul95"])
    assert n_order == 4, f"Expected 4/4 eastward order/sign, got {n_order}"
    assert n_strict == 3, f"Expected 3/4 strict passes, got {n_strict}"
    assert ca["matched_stationary_controls_fa"] == 0
    assert doc["offpath_census_05b"]["eligible_with_telemetry"] == 0
    print(json.dumps({
        "n_blind_sols": n_total,
        "n_predicted_order_eastward": n_order,
        "n_strict_gate_pass": n_strict,
        "controls_fa": f"{ca['matched_stationary_controls_fa']}/{ca['matched_stationary_controls_total']}",
        "binomial_p": float(f"{p_binom:.4e}"),
        "claude_blind_r_raw": ca["claude_blind_r_raw"],
        "claude_blind_r_demeaned": ca["claude_blind_r_demeaned"],
        "codex_rover_still_rows": ca["codex_rover_still_rows"],
        "github_repo": doc["repository_url"],
        "flywheel_node": doc["flywheel_node_url"],
    }, indent=2))


if __name__ == "__main__":
    main()
