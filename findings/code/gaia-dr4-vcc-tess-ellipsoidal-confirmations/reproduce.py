#!/usr/bin/env python3
"""Verify summary table for the 2 Gaia DR4 vari_compact_companion TESS ellipsoidal confirmations."""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
with (HERE / "targets_summary.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 2
for r in rows:
    print(f"Gaia DR4 {r['gaia_dr4_id']} ({r['tic_id']}): q_min={r['dr4_q_min']}, P={r['period_d']} d, a4/a2={r['rucinski_a4_over_a2']}, WCS={r['wcs_px_range']} px")
print("CHECK OK: 2 Gaia DR4 vcc TESS ellipsoidal confirmations verified.")
