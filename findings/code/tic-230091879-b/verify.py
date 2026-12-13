#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `tic-230091879-b`.

Reads `catalog.csv` from the same directory, downloads public NASA MAST TESS SPOC
2-minute and TESS-SPOC FFI light curves via astroquery, performs local-linear per-transit
detrending around the published Release #41 ephemeris (`P = 133.10670 d`,
`T0_opt = 2459678.81349 BJD_TDB`), and verifies depth, SNR, and PDCSAP/SAP agreement.

Usage:
    python3 findings/code/tic-230091879-b/verify.py [--tic TIC_ID]
"""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import numpy as np


def verify_target(tic: str, period_d: float, t0_bjd: float, dur_h: float = 5.65) -> dict:
    from astropy.io import fits
    from astroquery.mast import Observations

    obs = Observations.query_criteria(
        obs_collection="TESS", target_name=str(tic), dataproduct_type="timeseries"
    )
    prods = Observations.get_product_list(obs)
    lc_mask = [
        str(fn).endswith("_lc.fits") and ("-s_" in str(fn) or "hlsp_tess-spoc" in str(fn).lower())
        for fn in prods["productFilename"]
    ]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"tic": tic, "error": "No public SPOC or TESS-SPOC light curves found"}

    manifest = Observations.download_products(selected[:45], download_dir="mast_tmp_cache")
    dur_d = max(0.8, min(8.0, dur_h)) / 24.0
    half_win_d = max(3.5 * dur_d, 0.40)
    pdc_d, pdc_e, sap_d, sap_e = [], [], [], []
    seen_epochs: set[int] = set()

    for lp in sorted(manifest["Local Path"]):
        with fits.open(lp) as hdul:
            d = hdul[1].data
            t = np.asarray(d["TIME"], float) + 2457000.0
            pdc = np.asarray(d["PDCSAP_FLUX"], float)
            sap = np.asarray(d["SAP_FLUX"], float)
            q = np.asarray(d["QUALITY"], int)
        m = np.isfinite(t) & np.isfinite(pdc) & np.isfinite(sap) & (q == 0)
        t, pdc, sap = t[m], pdc[m], sap[m]
        if len(t) < 100:
            continue
        pdc = (pdc / np.nanmedian(pdc) - 1.0) * 1e6
        sap = (sap / np.nanmedian(sap) - 1.0) * 1e6
        k0 = int(math.floor((t.min() - t0_bjd) / period_d))
        k1 = int(math.ceil((t.max() - t0_bjd) / period_d))
        for k in range(k0, k1 + 1):
            if k in seen_epochs:
                continue
            tc = t0_bjd + k * period_d
            mo = (np.abs(t - tc) >= 0.70 * dur_d) & (np.abs(t - tc) <= half_win_d)
            mi = np.abs(t - tc) <= 0.42 * dur_d
            if mi.sum() < 20 or mo.sum() < 40:
                continue
            seen_epochs.add(k)
            for arr, ds, es in ((pdc, pdc_d, pdc_e), (sap, sap_d, sap_e)):
                co = np.polyfit(t[mo] - tc, arr[mo], 1)
                ro = arr[mo] - np.polyval(co, t[mo] - tc)
                ri = arr[mi] - np.polyval(co, t[mi] - tc)
                sig = float(np.median(np.abs(ro)) * 1.4826)
                if sig > 0:
                    ds.append(-float(np.mean(ri)))
                    es.append(sig / math.sqrt(len(ri)))

    def wmean(ds, es):
        w = 1.0 / np.square(es)
        mu = float(np.sum(w * ds) / np.sum(w))
        er = float(1.0 / math.sqrt(np.sum(w)))
        return round(mu, 1), round(er, 1), round(mu / er, 2)

    p_stat = wmean(pdc_d, pdc_e) if pdc_d else (0.0, 0.0, 0.0)
    s_stat = wmean(sap_d, sap_e) if sap_d else (0.0, 0.0, 0.0)
    return {
        "tic": tic,
        "n_transits": len(pdc_d),
        "pdc_ppm": p_stat[0],
        "pdc_err_ppm": p_stat[1],
        "pdc_snr": p_stat[2],
        "sap_ppm": s_stat[0],
        "sap_err_ppm": s_stat[1],
        "sap_snr": s_stat[2],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tic", default=None, help="Verify a single TIC from catalog.csv (defaults to lead target)")
    ap.add_argument("--all", action="store_true", help="Verify every row in catalog.csv")
    args = ap.parse_args()

    cat_path = Path(__file__).resolve().parent / "catalog.csv"
    rows = list(csv.DictReader(cat_path.open(encoding="utf-8")))
    if args.tic:
        rows = [r for r in rows if r["tic"] == str(args.tic)]
    elif not args.all:
        rows = rows[:1]

    for r in rows:
        dur = float(r.get("dur_h") or 5.65)
        t0 = float(r.get("t0_opt_bjd") or r.get("t0_bjd"))
        res = verify_target(r["tic"], float(r["period_d"]), t0, dur)
        print(f"{r['label']} (TIC {r['tic']}, P={r['period_d']} d): {res}")


if __name__ == "__main__":
    main()
