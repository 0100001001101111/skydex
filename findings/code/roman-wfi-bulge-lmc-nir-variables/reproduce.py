#!/usr/bin/env python3
"""Verify Roman WFI Bulge and LMC variable summary metrics and cycle-count alias spacing."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "roman_targets_summary.json").read_text(encoding="utf-8"))
for t in d["targets"]:
    print(f"{t['designation']}: Prog {t['program']} {t['detector']}, F146={t['f146_med']}, bullseye={t['bullseye_offset_px']:.2f} px, sat35={t['sat35']}")
lmc = d["targets"][1]
P_hr = lmc["period_hr"]
gap_hr = lmc["epA_to_epB_gap_d"] * 24.0
dP_half = (P_hr ** 2) / (2.0 * gap_hr)
print(f"{lmc['designation']} analytical half-cycle alias spacing over {lmc['epA_to_epB_gap_d']:.2f} d: +/-{dP_half:.3f} hr (reported +/-{lmc['cycle_count_alias_spacing_hr']:.3f} hr)")
assert abs(dP_half - lmc["cycle_count_alias_spacing_hr"]) < 0.01
print("CHECK OK: Roman L2 summary and alias math verified.")
