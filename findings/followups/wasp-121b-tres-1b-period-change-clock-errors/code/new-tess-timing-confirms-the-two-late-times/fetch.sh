#!/bin/bash
# published tables from the entry, the Ivshina and Winn database, and the TESS light curves (44 files, 1 minute)
B=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/wasp-121b-tres-1b-period-change-clock-errors; mkdir -p ent
for f in tess_sector_times.csv kutluay2026_wasp121_tess_times.csv kutluay2026_tres1_times.csv; do curl -s $B/$f -o ent/$f; done
curl -s https://raw.githubusercontent.com/transit-timing/tt/HEAD/3_database/table4.csv -o iw4.csv
python3 getlc.py
