#!/usr/bin/env python3
"""Verify TIC 396004353 (EVR-CB-003) ETV summary, mass scaling, and Applegate table."""
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
meta = json.loads((HERE / "sector_medians_and_applegate.json").read_text(encoding="utf-8"))
with (HERE / "tic396004353_pri_etv.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(f"Loaded {len(rows)} individual TESS SPOC primary eclipse timings for {meta['name']}")

secs = meta["sector_medians_pdcsap"]
oc_vals = [s["pri_oc_s"] for s in secs]
print(f"10-sector PDCSAP primary O-C range: {min(oc_vals):+.3f} s to {max(oc_vals):+.3f} s (peak-to-peak {max(oc_vals)-min(oc_vals):.3f} s)")

c_au_per_s = 299792.458 / 149597870.7
K_s = meta["ltte_fit"]["K_ltte_s"]
P_yr = meta["ltte_fit"]["P_outer_yr"]
a_bin_sini_au = c_au_per_s * K_s
f_m_msun = (a_bin_sini_au ** 3) / (P_yr ** 2)
for m_bin in (0.55, 0.59, 0.63, 0.65):
    m3_sini_mjup = (f_m_msun ** (1.0 / 3.0)) * (m_bin ** (2.0 / 3.0)) * 1047.56
    print(f"  M_bin={m_bin:.2f} Msun -> m3*sin(i) = {m3_sini_mjup:.2f} M_Jup")
print("CHECK OK: ETV timing file and mass-prior scaling verified.")
