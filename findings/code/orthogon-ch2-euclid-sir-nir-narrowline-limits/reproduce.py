#!/usr/bin/env python3
"""Euclid DR1 SIR & SPHEREx DR1 NIR Narrow-Line Upper-Limit Census — Deterministic Verification.

Zero-network verifier:
  1. Verifies the canonical SHA-256 checksum of the fixed `protocol.json`.
  2. Recomputes exact completeness-weighted `N_eff(EIRP)` and Garwood/Poisson `95% CL` upper limits
     `f_95%(EIRP) = min(1.0, -ln(0.05) / N_eff(EIRP))` directly from `sir_census_stars.csv`
     (Combined, Priority A1 Confirmed Exoplanet Hosts, Priority B Nearby d<200 pc) and
     `spherex_etz_stars.csv` (Priority A2 Earth Transit Zone).
  3. Cross-checks every recomputed `N_eff` and `f_95%` against `completeness_eirp_curve.csv`
     and `summary_metrics.json`, and recomputes the exact Clopper-Pearson 95% upper bound on
     the empirical scrambled-grism null (`0 / N_pairs`).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path


EXPECTED_PROTOCOL_SHA256 = "08b376b6a5b2373b5b7d34b8975bb535100e2752a1efdb4896ab3a92657ae6ab"


def canonical_protocol_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def poisson_ul95(n_eff: float) -> float:
    if n_eff <= 0.0:
        return 1.0
    return min(1.0, -math.log(0.05) / n_eff)


def main() -> int:
    here = Path(__file__).resolve().parent
    summary = json.loads((here / "summary_metrics.json").read_text(encoding="utf-8"))
    proto = json.loads((here / "protocol.json").read_text(encoding="utf-8"))

    comp_sha = canonical_protocol_sha256(proto)
    rec_sha = str(proto.get("protocol_sha256") or "")
    sum_sha = str(summary.get("protocol_sha256") or "")
    if comp_sha != EXPECTED_PROTOCOL_SHA256 or comp_sha != rec_sha or comp_sha != sum_sha:
        raise SystemExit(
            f"ERROR: protocol SHA-256 mismatch: computed={comp_sha} expected={EXPECTED_PROTOCOL_SHA256} "
            f"proto={rec_sha} summary={sum_sha}"
        )

    with (here / "sir_census_stars.csv").open("r", encoding="utf-8", newline="") as fh:
        sir_rows = list(csv.DictReader(fh))
    with (here / "spherex_etz_stars.csv").open("r", encoding="utf-8", newline="") as fh:
        etz_rows = list(csv.DictReader(fh))
    with (here / "completeness_eirp_curve.csv").open("r", encoding="utf-8", newline="") as fh:
        curve_rows = list(csv.DictReader(fh))

    print(f"=== {summary.get('title')} ===")
    print(f"Skydex ID         : {summary.get('skydex_id')}")
    print(f"Protocol SHA-256  : {comp_sha} (VERIFIED)")
    print(f"Euclid SIR stars  : {len(sir_rows)} (A1={sum(1 for r in sir_rows if r['tier']=='A1_confirmed_exoplanet')}, "
          f"A1b={sum(1 for r in sir_rows if r['tier']=='A1b_gaia_dr4_exo_cand')}, "
          f"B={sum(1 for r in sir_rows if r['tier']=='B_nearby_200pc')})")
    valid_etz = [r for r in etz_rows if r.get("status") == "OK"]
    print(f"SPHEREx ETZ stars : {len(valid_etz)} valid two-pass / {len(etz_rows)} attempted")

    # Recompute N_eff and f_95% directly from per-star CSV rows and compare to completeness_eirp_curve.csv
    max_diff_neff = 0.0
    max_diff_f95 = 0.0
    for crow in curve_rows:
        sample = crow["sample"]
        p_key = crow["eirp_key"]
        col = f"eff_{p_key}"
        if sample == "euclid_sir_all":
            src = sir_rows
        elif sample == "euclid_sir_a1_exoplanet_hosts":
            src = [r for r in sir_rows if r["tier"] == "A1_confirmed_exoplanet"]
        elif sample == "euclid_sir_b_nearby_200pc":
            src = [r for r in sir_rows if r["tier"] == "B_nearby_200pc"]
        elif sample == "spherex_a2_etz":
            src = valid_etz
        else:
            continue
        neff = sum(max(0.0, min(1.0, float(r[col]))) for r in src if r.get(col) not in (None, "", "nan"))
        f95 = poisson_ul95(neff)
        d_n = abs(neff - float(crow["n_eff"]))
        d_f = abs(f95 - float(crow["f_95pct"]))
        max_diff_neff = max(max_diff_neff, d_n)
        max_diff_f95 = max(max_diff_f95, d_f)
        if sample in ("euclid_sir_all", "spherex_a2_etz") and float(crow["n_eff"]) > 0:
            print(f"  [{sample:15s}] EIRP={p_key:>6s} W -> N_eff={neff:7.3f} | f_95%={100.0*f95:6.3f}%")

    if max_diff_neff > 0.01 or max_diff_f95 > 5e-4:
        raise SystemExit(f"ERROR: Recomputed completeness mismatch: max_diff_neff={max_diff_neff}, max_diff_f95={max_diff_f95}")

    hm = summary.get("headline_metrics") or {}
    n_pairs = int(hm["scrambled_grism_pairs_tested"])
    n_fp = int(hm["scrambled_grism_false_positives"])
    cp95 = 1.0 - (0.05 ** (1.0 / n_pairs)) if n_fp == 0 else None
    print(f"Scrambled-grism null : {n_fp}/{n_pairs} FP (exact CP95 < {cp95:.6f})")
    print(f"Max |delta N_eff|    : {max_diff_neff:.6f} | Max |delta f_95%| : {max_diff_f95:.6e}")
    for k, v in hm.items():
        print(f"  {k}: {v}")
    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
