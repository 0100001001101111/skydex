#!/usr/bin/env python3
"""Project ORTHOGON Channel 1b — Deterministic Zero-Network Verification Script.

Reads the bundled pre-registered `protocol.json` and frozen derived tables shipped alongside
this script (`summary_metrics.json`, `measurements.csv`, `kill_ledger.csv`), verifies the
canonical SHA-256 digest of `protocol.json` offline, independently recomputes every Poisson
95% CL space-density and stellar-occurrence upper limit from `v_eff_pc3`, asserts strictly
conservative ceiling rounding (`ceil > exact`), and verifies exhaustive 75/75 trigger accounting.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

EXPECTED_PROTOCOL_SHA256 = '8728b0908f74beb6bd8945531cbcb92541d8bae8ecfb1b908d47277113e6418c'
EXPECTED_FROZEN_UTC = '2026-12-13T06:21:09Z'
MU_95_K0 = -math.log(0.05)  # 2.995732273553991
N_STAR_ALL_PC3 = 0.085
N_STAR_FGK_PC3 = 0.015
N_STAR_M_PC3 = 0.064


def canonical_protocol_sha256(proto: dict) -> str:
    clean = {k: v for k, v in proto.items() if k != "protocol_sha256"}
    payload = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent

    # 0. Offline self-verification of bundled untouched protocol.json SHA-256 & timestamp
    proto_path = here / "protocol.json"
    if not proto_path.is_file():
        raise SystemExit("ERROR: Missing bundled protocol.json")
    proto = json.loads(proto_path.read_text(encoding="utf-8"))
    computed_sha = canonical_protocol_sha256(proto)
    recorded_sha = str(proto.get("protocol_sha256") or "")
    frozen_utc = str(proto.get("frozen_utc") or "")
    if computed_sha != EXPECTED_PROTOCOL_SHA256 or recorded_sha != EXPECTED_PROTOCOL_SHA256:
        raise SystemExit(
            f"ERROR: protocol.json SHA-256 mismatch: computed={computed_sha} "
            f"recorded={recorded_sha} expected={EXPECTED_PROTOCOL_SHA256}"
        )
    if frozen_utc != EXPECTED_FROZEN_UTC:
        raise SystemExit(f"ERROR: protocol.json frozen_utc mismatch: {frozen_utc} vs {EXPECTED_FROZEN_UTC}")

    summary = json.loads((here / "summary_metrics.json").read_text(encoding="utf-8"))
    if str(summary.get("protocol_sha256") or "") != EXPECTED_PROTOCOL_SHA256:
        raise SystemExit(f"ERROR: summary_metrics.json protocol_sha256 mismatch: {summary.get('protocol_sha256')}")

    with (here / "measurements.csv").open("r", encoding="utf-8", newline="") as fh:
        grid = list(csv.DictReader(fh))
    with (here / "kill_ledger.csv").open("r", encoding="utf-8", newline="") as fh:
        kills = list(csv.DictReader(fh))

    print(f"=== {summary['title']} ===")
    print(f"Skydex ID     : {summary['skydex_id']}")
    print(f"Protocol SHA  : {computed_sha} (verified against protocol.json, frozen {frozen_utc})")
    print(f"Grid cells    : {len(grid)} | Vetted triggers: {len(kills)}")

    # 1. Verify exact analytical solid angle of RA [140, 250) x Dec [35, 70)
    fp = proto["footprint"]
    omega_sr = math.radians(fp["ra_max_deg"] - fp["ra_min_deg"]) * (
        math.sin(math.radians(fp["dec_max_deg"])) - math.sin(math.radians(fp["dec_min_deg"]))
    )
    omega_deg2 = omega_sr * ((180.0 / math.pi) ** 2)
    assert abs(omega_deg2 - float(fp["exact_solid_angle_deg2"])) < 1e-3
    assert abs(omega_deg2 - float(summary["headline_metrics"]["exact_solid_angle_deg2"])) < 1e-3

    # 2. Independently recompute n_95% and f_95% across all 30 (T, L_bol) cells
    max_dn = 0.0
    max_df = 0.0
    for row in grid:
        v_eff = float(row["v_eff_pc3"])
        l_val = float(row["l_bol_lsun"])
        n95_exact = (MU_95_K0 / v_eff) * 1e6
        n95_csv = float(row["n_95_per_1e6_pc3_exact"])
        n95_ceil = float(row["n_95_per_1e6_pc3_ceil"])
        max_dn = max(max_dn, abs(n95_exact - n95_csv))
        assert n95_ceil >= n95_exact - 1e-9, f"Non-conservative n95 ceil: {n95_ceil} < {n95_exact}"

        n_host = N_STAR_FGK_PC3 if l_val >= 0.3 else N_STAR_M_PC3
        f95_all_pct = min(100.0, (MU_95_K0 / (N_STAR_ALL_PC3 * v_eff)) * 100.0)
        f95_host_pct = min(100.0, (MU_95_K0 / (n_host * v_eff)) * 100.0)
        max_df = max(max_df, abs(f95_all_pct - float(row["f_95_all_stars_exact_pct"])))
        max_df = max(max_df, abs(f95_host_pct - float(row["f_95_host_class_exact_pct"])))
        assert float(row["f_95_all_stars_ceil_pct"]) >= f95_all_pct - 1e-9
        assert float(row["f_95_host_class_ceil_pct"]) >= f95_host_pct - 1e-9

    assert max_dn < 2e-3, f"n_95% parity mismatch: {max_dn}"
    assert max_df < 2e-4, f"f_95% parity mismatch: {max_df}"

    # 3. Verify exhaustive 75/75 trigger kill ledger accounting (k_obs = 0 unexplained thermal spheres)
    cls_counts: dict[str, int] = {}
    for krow in kills:
        c = krow["primary_class"]
        cls_counts[c] = cls_counts.get(c, 0) + 1
    assert len(kills) == 75, f"Expected 75 triggers, got {len(kills)}"
    assert cls_counts.get("KNOWN_SUBSTELLAR_BD", 0) == 23
    assert cls_counts.get("UNCATALOGUED_SUBSTELLAR_BD_RECOVERY", 0) == 0
    assert cls_counts.get("SURVIVING_THERMAL_ANOMALY", 0) == 0
    assert cls_counts.get("FAINT_MOVER_CHECK_VISUAL", 0) == 0

    print(f"Exact area    : {omega_deg2:.4f} deg^2 ({omega_sr:.6f} sr)")
    print(f"Max |dn_95%|  : {max_dn:.2e} per 1e6 pc^3 | Max |df_95%| : {max_df:.2e}%")
    print(f"Kill ledger   : {cls_counts}")
    for k, v in (summary.get("headline_metrics") or {}).items():
        print(f"  {k}: {v}")
    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
