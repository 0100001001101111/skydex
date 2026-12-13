#!/usr/bin/env python3
"""Verify |e cos(omega)| from secondary eclipse phase for the 2 Southern CVZ eccentric detached EBs."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
with (HERE / "targets_summary.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    phi_s = float(r["sec_phase"])
    ecosw = abs((math.pi / 2.0) * (phi_s - 0.5))
    reported = float(r["abs_e_cos_w"])
    print(f"Gaia DR4 {r['gaia_dr4_id']} ({r['tic_id']}): P={r['P_orb_d']} d, phi_sec={phi_s:.4f} -> |e cos w|={ecosw:.4f} (reported {reported:.4f}), Kopal/Sterne e_est={r['e_est_kopal_sterne']}")
    assert abs(ecosw - reported) < 0.005
print("CHECK OK: eccentric eclipse phase geometry verified.")
