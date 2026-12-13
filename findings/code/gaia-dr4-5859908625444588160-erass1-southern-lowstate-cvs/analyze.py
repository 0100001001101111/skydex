#!/usr/bin/env python3
"""
Self-contained verification script for 2 Southern-Hemisphere eRASS1 X-ray
cataclysmic variables characterized with Gaia DR4 66-month epoch photometry
(Phase 2c blind sweep across Dec < -28 deg; Gaia DR4 follow-up to the
Schwope et al. Oct 2026 A&A eRASS1 CV catalog):

  1. Gaia DR4 5859908625444588160 = 1eRASS J123632.5-664601 / 2SXPS J123632.4-664557
     (Lead): Discovers two +2.64 to +2.89 mag (93.0% flux loss) multi-month
     achromatic low states + hard Swift 2SXPS X-ray luminosity, challenging
     Schwope et al. (2026)'s tentative "DN cand" classification in favor of a
     VY Scl novalike or magnetic polar / intermediate polar low-state CV.
  2. Gaia DR4 6056338782906799104 = 1eRASS J124129.2-605822
     (Companion): Independent Gaia DR4 5.1-yr light curve of the Schwope et al.
     (2026) eclipsing polar (P_orb = 2.22 hr), revealing 4 deep +2.04 to +2.50 mag
     (90.0% drop) eclipses superposed on 0.8-1.2 mag long-term state variations.

Reproduces all quoted low-state durations, achromatic BP/RP color drops,
X-ray luminosities (eRASS1 0.2-2.3 keV & Swift 2SXPS 0.3-10 keV), and
dereddened absolute magnitudes.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import pathlib
import numpy as np


DATA_DIR = pathlib.Path(__file__).resolve().parent
EPOCHS_CSV = DATA_DIR / "gaia_dr4_epochs.csv"
CATALOG_CSV = DATA_DIR / "catalog.csv"
PC_TO_CM = 3.08567758e18


def load_epochs_by_source(path: pathlib.Path) -> dict[str, dict[str, np.ndarray]]:
    grouped: dict[str, dict[str, list[float]]] = {}

    def parse_f(s: str) -> float:
        return float(s) if s.strip() else float("nan")

    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sid = row["source_id"].strip()
            if sid not in grouped:
                grouped[sid] = {
                    "g_time": [], "mjd": [], "year": [], "g_mag": [], "g_err": [],
                    "bp_mag": [], "rp_mag": [],
                }
            g = grouped[sid]
            g["g_time"].append(float(row["g_time_bjd_tcb_minus_2455197p5"]))
            g["mjd"].append(float(row["mjd_tcb"]))
            g["year"].append(float(row["year_utc"]))
            g["g_mag"].append(parse_f(row["g_mag"]))
            g["g_err"].append(parse_f(row["g_mag_err"]))
            g["bp_mag"].append(parse_f(row["bp_mag"]))
            g["rp_mag"].append(parse_f(row["rp_mag"]))
    return {sid: {k: np.array(v, dtype=float) for k, v in cols.items()} for sid, cols in grouped.items()}


def compute_lx(flux_cgs: float, flux_err_cgs: float, dist_pc: float) -> tuple[float, float]:
    factor = 4.0 * math.pi * (dist_pc * PC_TO_CM) ** 2
    return flux_cgs * factor, flux_err_cgs * factor


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump-plot", action="store_true", help="Print JSON timeseries points for lead object")
    args = ap.parse_args()

    data = load_epochs_by_source(EPOCHS_CSV)

    # 1. Lead: Gaia DR4 5859908625444588160 = 1eRASS J123632.5-664601 / 2SXPS J123632.4-664557
    sid1 = "5859908625444588160"
    d1 = data[sid1]
    t1, mjd1, yr1, g1, ge1 = d1["g_time"], d1["mjd"], d1["year"], d1["g_mag"], d1["g_err"]
    bp1, rp1 = d1["bp_mag"], d1["rp_mag"]
    q40_1 = float(np.nanpercentile(g1, 40))
    dg1 = g1 - q40_1
    deep1 = dg1 > 2.0
    inter1 = (dg1 > 0.5) & (~deep1)
    hi1 = ~deep1 & ~inter1

    plx1, plx1_e = 2.468244921903521, 0.06728501
    dist1 = 1000.0 / plx1
    dist1_e = dist1 * (plx1_e / plx1)
    ebv1 = 0.5456
    ag1 = 2.7 * ebv1
    mg1_raw = 18.21834 - 5.0 * math.log10(dist1 / 10.0)
    mg1_0 = mg1_raw - ag1
    mg1_hi_0 = q40_1 - 5.0 * math.log10(dist1 / 10.0) - ag1

    lx1_er, lx1_er_e = compute_lx(1.44883205e-12, 6.95054433e-14, dist1)
    lx1_sw, lx1_sw_e = compute_lx(8.424e-12, 7.5452e-13, dist1)
    lx1_sw_unabs, _ = compute_lx(1.111e-11, 9.9488e-13, dist1)

    ls1_ep1 = deep1 & (mjd1 < 57500)
    ls1_ep2 = deep1 & (mjd1 > 57500)
    dbp1 = float(np.nanmedian(bp1[deep1]) - np.nanmedian(bp1[hi1]))
    drp1 = float(np.nanmedian(rp1[deep1]) - np.nanmedian(rp1[hi1]))

    print(f"=== 1. Lead: Gaia DR4 {sid1} (1eRASS J123632.5-664601 / 2SXPS J123632.4-664557) ===")
    print(f"Distance          : d = {dist1:.1f} +/- {dist1_e:.1f} pc (plx = {plx1:.4f} +/- {plx1_e:.4f} mas)")
    print(f"Extinction & M_G  : E(B-V)_SFD = {ebv1:.4f} (A_G ~ {ag1:.2f}) -> M_G,mean,0 ~ {mg1_0:+.2f}, M_G,high,0 ~ {mg1_hi_0:+.2f}")
    print(f"Gaia DR4 epochs   : N = {len(t1)} (span {t1.max()-t1.min():.1f} d), high-state q40 = {q40_1:.4f} mag, min G = {g1.min():.4f}, max G = {g1.max():.4f}")
    print(f"Peak low-state dG : +{dg1.max():.4f} mag ({100*(1-10**(-0.4*dg1.max())):.1f}% flux lost)")
    print(f"Low State 1       : N={int(ls1_ep1.sum())} epochs, MJD {mjd1[ls1_ep1].min():.2f} - {mjd1[ls1_ep1].max():.2f} "
          f"(duration {mjd1[ls1_ep1].max()-mjd1[ls1_ep1].min():.1f} d), G = {g1[ls1_ep1].min():.3f} - {g1[ls1_ep1].max():.3f}")
    print(f"Intermediate fade : N={int(inter1.sum())} epochs, MJD {mjd1[inter1].min():.2f} - {mjd1[inter1].max():.2f}, G = {g1[inter1].min():.3f} - {g1[inter1].max():.3f}")
    print(f"Low State 2       : N={int(ls1_ep2.sum())} epochs, MJD {mjd1[ls1_ep2].min():.2f} - {mjd1[ls1_ep2].max():.2f}, "
          f"G = {g1[ls1_ep2].min():.3f} - {g1[ls1_ep2].max():.3f}")
    print(f"Achromatic drop   : median dBP = +{dbp1:.3f} mag, dRP = +{drp1:.3f} mag, d(BP-RP) = {dbp1-drp1:+.3f} mag")
    print(f"eRASS1 X-ray      : L_X (0.2-2.3 keV) = {lx1_er:.3e} +/- {lx1_er_e:.2e} erg/s (det_like_0 = 1848.8, sep = 0.60\")")
    print(f"Swift 2SXPS X-ray : L_X (0.3-10 keV)  = {lx1_sw:.3e} +/- {lx1_sw_e:.2e} erg/s obs ({lx1_sw_unabs:.3e} unabs, HR1 = +0.577)")

    # 2. Companion: Gaia DR4 6056338782906799104 = 1eRASS J124129.2-605822
    sid2 = "6056338782906799104"
    d2 = data[sid2]
    t2, mjd2, g2, ge2 = d2["g_time"], d2["mjd"], d2["g_mag"], d2["g_err"]
    bp2, rp2 = d2["bp_mag"], d2["rp_mag"]
    q40_2 = float(np.nanpercentile(g2, 40))
    dg2 = g2 - q40_2
    ecl2 = g2 > 20.0
    low2 = (dg2 > 0.5) & (~ecl2)
    hi2 = dg2 <= 0.5

    plx2, plx2_e = 2.3624240530815355, 0.091739066
    dist2 = 1000.0 / plx2
    dist2_e = dist2 * (plx2_e / plx2)
    ebv2 = 1.2864
    ag2_max = 2.7 * ebv2
    mg2_raw = 18.534853 - 5.0 * math.log10(dist2 / 10.0)
    mg2_0_min = mg2_raw - ag2_max
    lx2_er, lx2_er_e = compute_lx(1.4655795e-13, 2.53458905e-14, dist2)

    print(f"\n=== 2. Companion: Gaia DR4 {sid2} (1eRASS J124129.2-605822, Schwope+2026 Polar P=2.22 hr) ===")
    print(f"Distance          : d = {dist2:.1f} +/- {dist2_e:.1f} pc (plx = {plx2:.4f} +/- {plx2_e:.4f} mas)")
    print(f"Extinction & M_G  : E(B-V)_SFD = {ebv2:.4f} (upper bound at b=+1.88 deg) -> M_G,raw = {mg2_raw:+.2f}, M_G,0 >= {mg2_0_min:+.2f}")
    print(f"Gaia DR4 epochs   : N = {len(t2)} (span {t2.max()-t2.min():.1f} d), q40 = {q40_2:.4f}, min G = {g2.min():.4f}, max G = {g2.max():.4f}")
    print(f"Deep eclipses     : N = {int(ecl2.sum())} (G > 20.0, peak dG = +{dg2.max():.4f} mag, {100*(1-10**(-0.4*dg2.max())):.1f}% flux lost)")
    for idx in np.where(ecl2)[0]:
        print(f"  MJD_TCB {mjd2[idx]:.5f}: G = {g2[idx]:.4f} +/- {ge2[idx]:.4f} (dG = +{dg2[idx]:.3f})")
    print(f"Low/int state     : N = {int(low2.sum())} epochs at G = {g2[low2].min():.3f} - {g2[low2].max():.3f} (vs high state min {g2[hi2].min():.3f})")
    print(f"eRASS1 X-ray      : L_X (0.2-2.3 keV) = {lx2_er:.3e} +/- {lx2_er_e:.2e} erg/s (det_like_0 = 91.3, sep = 2.90\")")

    if args.dump_plot:
        hi_pts = [[round(float(yr1[i]), 4), round(float(g1[i]), 4), round(float(ge1[i]), 4)] for i in np.where(~deep1)[0]]
        ls_pts = [[round(float(yr1[i]), 4), round(float(g1[i]), 4), round(float(ge1[i]), 4)] for i in np.where(deep1)[0]]
        print("\n=== PLOT_JSON ===")
        print(json.dumps({"high_int": hi_pts, "low_state": ls_pts}))


if __name__ == "__main__":
    main()
