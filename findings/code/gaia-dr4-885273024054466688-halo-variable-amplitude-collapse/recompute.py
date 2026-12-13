#!/usr/bin/env python3
"""
Standalone reproducibility script for Gaia DR4 885273024054466688 (ZTF18aaaaqjl).
Recomputes periodogram peaks, 2018-2023 vs 2024-2025 amplitude collapse statistics,
independent ZTF field agreement, color-magnitude slope, and control-star RMS directly
from the committed CSV tables in this directory.
"""
from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd
from scipy import signal, stats

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    gaia = pd.read_csv(HERE / "gaia_dr4_epochs.csv")
    ztf = pd.read_csv(HERE / "ztf_nightly.csv")

    zr = ztf[ztf["series"] == "target_zr"].copy()
    zg = ztf[ztf["series"] == "target_zg"].copy()

    # Collapse per-field rows to unique nightly medians for overall time series
    zr_n = zr.groupby(np.floor(zr["mjd"]).astype(int)).agg(mjd=("mjd", "median"), mag=("mag", "median")).reset_index(drop=True)
    zg_n = zg.groupby(np.floor(zg["mjd"]).astype(int)).agg(mjd=("mjd", "median"), mag=("mag", "median")).reset_index(drop=True)

    periods = np.linspace(20.0, 400.0, 20000)
    ang = 2.0 * np.pi / periods

    def ls_peak(t: np.ndarray, m: np.ndarray) -> tuple[float, float]:
        p = signal.lombscargle(t - t.min(), m - np.median(m), ang, precenter=True, normalize=True)
        i = int(np.argmax(p))
        return round(float(periods[i]), 3), round(float(p[i]), 3)

    pre_r = zr_n[zr_n["mjd"] < 60310.0]
    post_r = zr_n[zr_n["mjd"] >= 60310.0]
    pre_g = zg_n[zg_n["mjd"] < 60310.0]
    post_g = zg_n[zg_n["mjd"] >= 60310.0]

    amp_pre_r = float(np.percentile(pre_r["mag"], 95) - np.percentile(pre_r["mag"], 5))
    amp_post_r = float(np.percentile(post_r["mag"], 95) - np.percentile(post_r["mag"], 5))
    amp_pre_g = float(np.percentile(pre_g["mag"], 95) - np.percentile(pre_g["mag"], 5))
    amp_post_g = float(np.percentile(post_g["mag"], 95) - np.percentile(post_g["mag"], 5))

    _, lev_r_p = stats.levene(pre_r["mag"], post_r["mag"])
    _, lev_g_p = stats.levene(pre_g["mag"], post_g["mag"])

    # Independent ZTF fields (614 vs 1659)
    fields_out = {}
    for fid, grp in zr.groupby("field"):
        a = grp[grp["mjd"] < 60310.0]["mag"].to_numpy()
        b = grp[grp["mjd"] >= 60310.0]["mag"].to_numpy()
        fields_out[int(fid)] = {
            "n_nights_pre24": int(len(a)),
            "amp_95_05_pre24": round(float(np.percentile(a, 95) - np.percentile(a, 5)), 3),
            "faintest_pre24": round(float(np.max(a)), 3),
            "n_nights_post24": int(len(b)),
            "amp_95_05_post24": round(float(np.percentile(b, 95) - np.percentile(b, 5)), 3),
            "faintest_post24": round(float(np.max(b)), 3),
        }

    # Color-magnitude correlation on same-night pairs
    ng = zg_n.assign(night=np.floor(zg_n["mjd"]).astype(int)).set_index("night")["mag"]
    nr = zr_n.assign(night=np.floor(zr_n["mjd"]).astype(int)).set_index("night")["mag"]
    common = ng.index.intersection(nr.index)
    r_p = nr.loc[common].to_numpy()
    gr_p = (ng.loc[common] - nr.loc[common]).to_numpy()
    rho_gr, p_gr = stats.spearmanr(r_p, gr_p)

    # Control stars robust RMS
    ctrl_rms = {}
    for sname in ("ctrl1_zr", "ctrl2_zr", "ctrl3_zr"):
        cm = ztf[ztf["series"] == sname]["mag"].to_numpy()
        if len(cm):
            med = float(np.median(cm))
            ctrl_rms[sname] = round(float(1.4826 * np.median(np.abs(cm - med))), 4)

    out = {
        "gaia_dr4_n_transits": int(len(gaia)),
        "gaia_dr4_range_g": round(float(gaia["g_mag"].max() - gaia["g_mag"].min()), 3),
        "ls_gaia_g": ls_peak(gaia["g_mjd"].to_numpy(), gaia["g_mag"].to_numpy()),
        "ls_zr_2018_2023": ls_peak(pre_r["mjd"].to_numpy(), pre_r["mag"].to_numpy()),
        "ls_zg_2018_2023": ls_peak(pre_g["mjd"].to_numpy(), pre_g["mag"].to_numpy()),
        "ls_zr_2024_2025": ls_peak(post_r["mjd"].to_numpy(), post_r["mag"].to_numpy()),
        "zr_amp_95_05_pre24_to_post24": [round(amp_pre_r, 3), round(amp_post_r, 3)],
        "zr_levene_p": float(f"{lev_r_p:.3e}"),
        "zg_amp_95_05_pre24_to_post24": [round(amp_pre_g, 3), round(amp_post_g, 3)],
        "zg_levene_p": float(f"{lev_g_p:.3e}"),
        "ztf_fields": fields_out,
        "color_mag_spearman": {"n_pairs": int(len(common)), "rho": round(float(rho_gr), 3), "p": float(f"{p_gr:.3e}")},
        "control_robust_rms_mag": ctrl_rms,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
