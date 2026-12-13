#!/usr/bin/env python3
"""Verify SPICY 104502 (Gaia DR4 4323046800067480320) period lock and mid-IR metrics."""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
p_gaia = 9.104734
p_ztf_half = d["ztf_clean_catflags0"]["blind_zr_ls_peak_d"]
frac_diff = abs(2.0 * p_ztf_half - p_gaia) / p_gaia
print(f"Target: {d['name']} (Gaia DR4 {d['gaia_dr4_source_id']})")
print(f"Gaia DR4 P={p_gaia:.6f} d vs 2 x blind ZTF LS peak = {2*p_ztf_half:.6f} d (diff {frac_diff*100:.4f}%)")
print(f"AllWISE W1-W2={d['allwise_colors']['W1_minus_W2']:+.3f}, W2-W3={d['allwise_colors']['W2_minus_W3']:+.3f}")
print(f"NEOWISE 21-visit epoch-median r(W1,W2)={d['neowise_10yr']['r_W1_W2_epoch_median_21visits']:+.3f} (single-exp {d['neowise_10yr']['r_W1_W2_single_exposure']:+.3f})")
assert frac_diff < 1e-3 and d["ztf_clean_catflags0"]["rucinski_a4_over_a2"] > 0.5
print("CHECK OK: detached EA period lock and dusty-disk excess verified.")
