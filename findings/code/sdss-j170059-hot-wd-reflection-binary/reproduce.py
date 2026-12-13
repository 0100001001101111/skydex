#!/usr/bin/env python3
"""Verify derived reflection diagnostics for SDSS J170059.04+614440.6 (Gaia DR4 1630481877482706304)."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
amps = d["ztf_peak_to_peak_2A_mag"]
r_rg = amps["zr"] / amps["zg"]
r_ig = amps["zi"] / amps["zg"]
gaia_r = d["gaia_std_rp"] / d["gaia_std_bp"]
print(f"Target: {d['name']} (Gaia DR4 {d['gaia_dr4_source_id']})")
print(f"Period: {d['period_d']:.7f} d ({d['period_hr']:.5f} hr) over {d['ztf_baseline_yr']:.3f} yr ZTF (N={d['ztf_clean_n_obs']})")
print(f"ZTF peak-to-peak (2A): zg={amps['zg']:.4f}, zr={amps['zr']:.4f}, zi={amps['zi']:.4f} mag")
print(f"Redward slope ratios: zr/zg={r_rg:.2f}x, zi/zg={r_ig:.2f}x; Gaia std_rp/std_bp={gaia_r:.3f}")
assert r_ig > r_rg > 2.0 and gaia_r > 1.8
print("CHECK OK: monotonic 4-band red-rising reflection signature verified.")
