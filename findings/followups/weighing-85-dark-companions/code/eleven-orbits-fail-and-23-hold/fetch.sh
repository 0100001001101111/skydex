#!/bin/sh
# tables of the entry, Gaia visits, TESS light curves
set -e
mkdir -p src ep tess
U=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/weighing-85-dark-companions
curl -s -o src/c85.csv $U/companions_85.csv
curl -s -o src/main_sequence.csv $U/main_sequence.csv
# from the Gaia archive (TAP), for all gaia_dr4 in src/c85.csv:
#   nss.csv  SELECT * FROM gaiadr4.nss_two_body_orbit
#   gs.csv   SELECT * FROM gaiadr4.gaia_source
python3 dlg.py
python3 dlt.py
