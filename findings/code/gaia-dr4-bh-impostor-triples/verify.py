#!/usr/bin/env python3
"""Verify summary statistics of the 339-system Gaia DR4 compact hierarchical triple catalog."""
from __future__ import annotations

import csv
from pathlib import Path


def main() -> None:
    cat = Path(__file__).resolve().parent / "catalog.csv"
    rows = list(csv.DictReader(cat.open(encoding="utf-8")))
    m_hi = [r for r in rows if r.get("m2_msun") and float(r["m2_msun"]) >= 3.0]
    m_lo = [r for r in rows if r.get("m2_msun") and float(r["m2_msun"]) < 3.0]
    tess_dual = [r for r in rows if r.get("tess_verified_status") == "CONFIRMED_DUAL_EB"]
    etv_conf = [r for r in rows if "CONFIRMED" in str(r.get("etv_status", "")).upper()]
    print(f"Total Gaia DR4 catalog systems : {len(rows)}")
    print(f"Companion mass M2 >= 3 M_sun   : {len(m_hi)}")
    print(f"Companion mass M2 <  3 M_sun   : {len(m_lo)}")
    print(f"TESS CONFIRMED_DUAL_EB         : {len(tess_dual)}")
    print(f"Confirmed ETV/LTTE systems     : {len(etv_conf)}")


if __name__ == "__main__":
    main()
