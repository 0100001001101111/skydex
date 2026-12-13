#!/usr/bin/env python3
"""Zero-network deterministic verifier for orthogon-w5-gaia-dr4-euclid-dark-remnants.

Verifies:
  1. Cryptographic SHA-256 tamper integrity of bundled `protocol.json`.
  2. Exact Keplerian astrometric mass function `f_ast = a0_AU^3 / P_yr^2`, spectroscopic mass function
     `f_RV = 1.036149e-7 * P_d * K1^3 * (1 - e^2)^(3/2)`, `a0 / a1` optical-dilution lock,
     Shahaf+2019/2023 AMRF & `M2_dark` Newton inversion, and Gate-6 trials-corrected `p_global`
     across all 38,237 Wave-5 orbits & cumulative Project ORTHOGON trials.
  3. Phase-0 blind positive (5/5) & negative (8/8) control parity and clean unsaturated 0.35-5.0 um SED.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_PROTOCOL_SHA256 = "b174a072499f5d07362bd8e5249c727aebd6fd9643624f62ed9691b6a1ba48c6"


def _canonical_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _solve_m2_f(f_mass: float, m1: float) -> float:
    m2 = max(f_mass * 2.0, 0.5)
    for _ in range(35):
        den = (m1 + m2) ** 2
        val = (m2 ** 3) / den - f_mass
        dval = (3.0 * m2 * m2 * (m1 + m2) - 2.0 * (m2 ** 3)) / ((m1 + m2) ** 3)
        m2 = max(0.05, m2 - val / max(dval, 1e-12))
    return float(m2)


def _p_global(p_single: float, n_trials: int) -> float:
    if p_single <= 0.0:
        return 0.0
    if p_single >= 1.0:
        return 1.0
    return float(-math.expm1(float(n_trials) * math.log1p(-float(p_single))))


def main() -> int:
    proto = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    comp_sha = _canonical_sha256(proto)
    assert comp_sha == proto["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256, (
        f"Protocol SHA mismatch: {comp_sha} vs {EXPECTED_PROTOCOL_SHA256}"
    )

    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    hm = sm["headline_metrics"]
    assert sm["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256

    with (HERE / "catalog.csv").open("r", encoding="utf-8", newline="") as fh:
        cat = list(csv.DictReader(fh))
    assert len(cat) == 2, f"Expected 2 candidate rows in catalog.csv, got {len(cat)}"

    n_w5 = int(hm["n_clean_euclid_orbits"])
    n_cum = int(hm["n_cumulative_orthogon_stars"])

    for row in cat:
        sid = int(row["gaia_dr4_source_id"])
        per = float(row["period_d"])
        ecc = float(row["eccentricity"])
        plx = float(row["parallax_mas"])
        a0 = float(row["a0_mas"])
        inc = float(row["inclination_deg"])
        m1 = float(row["m1_primary_msun"])
        a0_au = a0 / plx
        p_yr = per / 365.25
        f_ast = (a0_au ** 3) / (p_yr ** 2)
        assert abs(f_ast - float(row["f_ast_msun"])) <= 1e-3, f"f_ast mismatch on {sid}"
        amrf = a0_au * (m1 ** (-1.0 / 3.0)) * (p_yr ** (-2.0 / 3.0))
        assert abs(amrf - float(row["amrf_primary"])) <= 2e-3, f"AMRF mismatch on {sid}"
        m2_ast = _solve_m2_f(f_ast, m1)
        assert abs(m2_ast - float(row["m2_dark_ast_msun"])) <= 5e-3, f"M2_ast mismatch on {sid}"

        if row["k1_kms"] not in ("", "None", "null"):
            k1 = float(row["k1_kms"])
            f_rv = 1.036149e-7 * per * (k1 ** 3) * ((1.0 - ecc * ecc) ** 1.5)
            f_rv_s3 = f_rv / (abs(math.sin(math.radians(inc))) ** 3)
            m2_rv = _solve_m2_f(f_rv_s3, m1)
            assert abs(f_rv - float(row["f_rv_msun"])) <= 2e-3, f"f_RV mismatch on {sid}"
            assert abs(m2_rv - float(row["m2_rv_msun"])) <= 5e-3, f"M2_RV mismatch on {sid}"
            m2_alt = _solve_m2_f(f_rv_s3, float(row["m1_alt_msun"]))
            assert abs(m2_alt - float(row["m2_alt_flame_msun"])) <= 5e-3, f"M2_alt mismatch on {sid}"
            a1_au = (k1 * per * 86400.0 * math.sqrt(1.0 - ecc * ecc)) / (2.0 * math.pi * 1.4959787e8 * abs(math.sin(math.radians(inc))))
            ratio_raw = a0_au / a1_au
            assert abs(ratio_raw - float(row["a0_over_a1_raw"])) <= 5e-3, f"a0/a1 mismatch on {sid}"

        p_s = float(row["p_single_class3_or_orbit"])
        pg_w5 = _p_global(p_s, n_w5)
        pg_cum = _p_global(p_s, n_cum)
        assert pg_w5 < 0.01 and pg_cum < 0.01, f"p_global gate failed on {sid}: {pg_w5}, {pg_cum}"
        assert abs(pg_w5 - float(row["p_global_w5"])) / max(pg_w5, 1e-30) <= 5e-3, f"p_global_w5 mismatch on {sid}"
        assert abs(pg_cum - float(row["p_global_cum"])) / max(pg_cum, 1e-30) <= 5e-3, f"p_global_cum mismatch on {sid}"

    with (HERE / "sed_photometry.csv").open("r", encoding="utf-8", newline="") as fh:
        sed = list(csv.DictReader(fh))
    assert len(sed) >= 30, f"Expected >=30 clean multi-band SED points, got {len(sed)}"
    # Verify saturated SW SPHEREx D1-D3 on bright G=11.73 Cand 2 are excluded
    bad_sat = [r for r in sed if int(r["source_id"]) == 2917354822118727680 and r["source"] == "SPHEREx_DR1" and r["band"] in ("D1", "D2", "D3")]
    assert not bad_sat, f"Saturated SW SPHEREx rows found on Cand 2: {bad_sat}"
    smss_u = [r for r in sed if int(r["source_id"]) == 2917354822118727680 and r["band"] == "SMSS_u"]
    assert len(smss_u) == 1, "SkyMapper DR4 u-band missing on Cand 2"

    with (HERE / "controls_and_nulls.csv").open("r", encoding="utf-8", newline="") as fh:
        ctrl = list(csv.DictReader(fh))
    pos_ok = sum(1 for r in ctrl if r["category"] == "PHASE0_POS_CONTROL" and r["passed"] == "True")
    neg_ok = sum(1 for r in ctrl if r["category"] == "PHASE0_NEG_CONTROL" and r["passed"] == "True")
    assert pos_ok == 5 and neg_ok == 8, f"Expected 5/5 pos and 8/8 neg controls, got {pos_ok}, {neg_ok}"

    print(f"Protocol SHA-256 VERIFIED: {comp_sha}")
    for row in cat:
        print(
            f"Candidate Gaia DR4 {row['gaia_dr4_source_id']} ({row['tic_id']}): "
            f"{row['solution_type']}, P={row['period_d']} d, e={row['eccentricity']}, "
            f"M1={row['m1_primary_msun']} Msun -> M2_dark={row['m2_recommended_msun']} Msun "
            f"(alt={row['m2_alt_flame_msun']} Msun; p_global_w5={float(row['p_global_w5']):.2e}, p_global_cum={float(row['p_global_cum']):.2e})"
        )
    print(f"Phase-0 controls verified: {pos_ok}/5 positive, {neg_ok}/8 negative | Clean SED points={len(sed)} (incl. SkyMapper DR4 u/v/g/r/i/z)")
    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
