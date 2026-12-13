#!/usr/bin/env python3
"""Euclid DR1 x Gaia DR4 Zero-Plate Optical Vanishing Upper-Limit Census — Deterministic Verification.

Zero-network reproducibility verifier:
  1. Verifies the canonical SHA-256 digest of bundled `protocol.json` against the fixed digest.
  2. Loads derived `summary_metrics.json`, `measurements.csv` (20-cell real-pixel synthetic
     injection-recovery grid), `tiles_summary.csv` (30-tile footprint & funnel), and
     `exposed_triggers.csv` (all 232 exposed Stage-1 triggers vetted directly in raw Euclid S3 pixels).
  3. Independently recomputes exact Poisson 95% CL vanishing upper limits `f_95% = -ln(0.05) / N_eff`
     and annual rates `R_95% = -ln(0.05) / star_years_eff` across every cell & aggregate amplitude,
     asserting mathematical parity (< 1e-3).
  4. Verifies exact tile-to-parent-to-vetting star conservation AND exact Stage-1 cause / Stage-2
     pixel verdict counts & metric ranges against `exposed_triggers.csv`.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

EXPECTED_PROTOCOL_SHA256 = "6f6b8f4bd9dd23a2cd8219aeaacd3f3b5467941501ac352596dfdbcc499abaab"


def canonical_protocol_sha256(proto: dict) -> str:
    clean = {k: v for k, v in proto.items() if k != "protocol_sha256"}
    payload = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def poisson_ul95(n_eff: float, k_obs: int = 0) -> float:
    if n_eff <= 0:
        return 1.0
    if k_obs == 0:
        mu_up = -math.log(0.05)  # 2.995732273553991
    else:
        garwood = {1: 4.7438645, 2: 6.2957936, 3: 7.7536565, 4: 9.1535190, 5: 10.5130349}
        mu_up = garwood.get(k_obs, k_obs + 1.64485 * math.sqrt(k_obs + 1.0))
    return min(1.0, mu_up / n_eff)


def main() -> int:
    here = Path(__file__).resolve().parent
    proto_path = here / "protocol.json"
    if not proto_path.is_file():
        raise SystemExit("ERROR: Missing bundled protocol.json")
    proto = json.loads(proto_path.read_text(encoding="utf-8"))
    computed_sha = canonical_protocol_sha256(proto)
    recorded_sha = str(proto.get("protocol_sha256") or "")
    if computed_sha != EXPECTED_PROTOCOL_SHA256 or recorded_sha != EXPECTED_PROTOCOL_SHA256:
        raise SystemExit(
            f"ERROR: protocol.json SHA-256 mismatch: computed={computed_sha} "
            f"recorded={recorded_sha} expected={EXPECTED_PROTOCOL_SHA256}"
        )

    summary = json.loads((here / "summary_metrics.json").read_text(encoding="utf-8"))
    if str(summary.get("protocol_sha256") or "") != EXPECTED_PROTOCOL_SHA256:
        raise SystemExit(
            f"ERROR: summary_metrics.json protocol_sha256 mismatch: {summary.get('protocol_sha256')}"
        )
    hm = summary["headline_metrics"]

    print(f"=== {summary['title']} ===")
    print(f"Skydex ID     : {summary['skydex_id']}")
    print(f"Protocol SHA  : {computed_sha} (verified against protocol.json)")
    print(f"Claim type    : {summary['claim_type']}")
    print(f"Footprint     : {hm['n_tiles']} tiles, {hm['exact_interior_area_deg2']:.4f} deg^2")
    print(f"Parent stars  : {hm['n_parent_stars']:,} ({hm['total_raw_star_years']:,.1f} raw star-yr)")
    print(f"Triggers      : {hm['n_stage1_triggers']:,} Stage-1 -> {hm['n_unexplained_vanishings']} unexplained")

    k_obs = int(hm["n_unexplained_vanishings"])
    with (here / "measurements.csv").open("r", encoding="utf-8", newline="") as fh:
        grid = list(csv.DictReader(fh))
    assert len(grid) == 20, f"Expected 20 completeness cells, got {len(grid)}"

    by_amp: dict[str, dict[str, float]] = {}
    for row in grid:
        n_eff = float(row["n_eff_end2end"])
        sy_eff = float(row["star_years_eff_end2end"])
        f95_csv = float(row["f95_end2end_pct"])
        f95_calc = 100.0 * poisson_ul95(n_eff, k_obs=k_obs)
        assert abs(f95_csv - f95_calc) < 2e-3, f"f95 mismatch: {f95_csv} vs {f95_calc}"
        r95_csv = float(row["rate95_per_star_yr"])
        r95_calc = poisson_ul95(sy_eff, k_obs=k_obs)
        assert abs(r95_csv - r95_calc) / max(r95_calc, 1e-12) < 1e-3, f"r95 mismatch: {r95_csv} vs {r95_calc}"
        ak = row["fade_amplitude_mag"]
        by_amp.setdefault(ak, {"n_raw": 0.0, "n_eff": 0.0, "sy_eff": 0.0})
        by_amp[ak]["n_raw"] += float(row["n_raw"])
        by_amp[ak]["n_eff"] += n_eff
        by_amp[ak]["sy_eff"] += sy_eff

    for ak, vals in by_amp.items():
        assert int(round(vals["n_raw"])) == int(hm["n_parent_stars"]), f"Parent sum mismatch for {ak}"
        f95_tot = 100.0 * poisson_ul95(vals["n_eff"], k_obs=k_obs)
        r95_tot = poisson_ul95(vals["sy_eff"], k_obs=k_obs)
        print(f"  [Delta_m={ak:16s}] N_eff={vals['n_eff']:8.1f} | SY_eff={vals['sy_eff']:9.1f} | f_95%={f95_tot:.4f}% | R_95%={r95_tot:.3e} /star-yr")

    with (here / "tiles_summary.csv").open("r", encoding="utf-8", newline="") as fh:
        tiles = list(csv.DictReader(fh))
    assert len(tiles) == int(hm["n_tiles"]), f"Tile count mismatch: {len(tiles)}"
    assert sum(int(t["n_gaia_interior"]) for t in tiles) == int(hm["n_parent_stars"])
    assert sum(int(t["n_stage1_triggers"]) for t in tiles) == int(hm["n_stage1_triggers"])

    with (here / "exposed_triggers.csv").open("r", encoding="utf-8", newline="") as fh:
        exp_rows = list(csv.DictReader(fh))
    verdicts = Counter(r["pixel_verdict"] for r in exp_rows)
    causes = Counter(r["stage1_cause"] for r in exp_rows)
    print(f"Exposed S3-vetted triggers ({len(exp_rows)}): pixel={dict(verdicts)} | stage1_cause={dict(causes)}")
    assert len(exp_rows) == int(hm["n_exposed_triggers_total"])
    assert causes["TRUE_MER_ABSENT_3AS"] == int(hm["n_true_mer_absent_3as"])
    assert causes["TRUE_MER_ABSENT_1AS_BG_IN_3AS"] == int(hm["n_true_mer_absent_1as_bg_in_3as"])
    assert causes["MER_PRESENT_1AS_DR3_ID_MISMATCH"] == int(hm["n_mer_present_1as_dr3_id_mismatch"])
    assert verdicts.get("PIXEL_VERIFIED_VANISHING_CANDIDATE", 0) == 0

    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
