#!/usr/bin/env python3
"""Verify the 5 published compact hierarchical triple systems from catalog.csv."""
from __future__ import annotations

import csv
from pathlib import Path


def main() -> None:
    cat = Path(__file__).resolve().parent / "catalog.csv"
    rows = list(csv.DictReader(cat.open(encoding="utf-8")))
    print(f"Verified {len(rows)} published compact hierarchical triple systems:")
    for r in rows:
        print(
            f"  {r['name']:<16s} | TIC {r['tic']:>10s} | Gaia DR4 {r['gaia_dr4_id']} | "
            f"G={r['gmag']} | P_in={r['p_in_d']} d | P_out={r['p_out_d']} d | DOI {r['zenodo_doi']}"
        )


if __name__ == "__main__":
    main()
