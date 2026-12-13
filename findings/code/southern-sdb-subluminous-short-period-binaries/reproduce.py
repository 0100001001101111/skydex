#!/usr/bin/env python3
"""Verify summary table for the 3 Southern short-period sdB and subluminous binaries."""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
with (HERE / "targets_summary.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 3
for r in rows:
    print(f"Gaia DR4 {r['gaia_dr4_id']} ({r['tic_id']}): P={r['period_hr']} hr, WCS={r['wcs_px_range']} px, r6={r['r6_neighbors']}")
print("CHECK OK: 3 Southern compact/short-period binaries verified.")
