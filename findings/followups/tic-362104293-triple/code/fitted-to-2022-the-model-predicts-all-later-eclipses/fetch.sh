#!/bin/bash
# TESS image cutouts (540 MB), official 2-minute light curves (70 MB), code and tables of the entry
mkdir -p tc lc2 src; B=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/tic-362104293-triple
for f in events.csv eclipses.csv gaia_transits.csv fit_triple.py diagnostics.json draws0.csv draws1.csv initial_draws0.csv; do curl -s $B/$f -o src/$f; done
python3 get.py; python3 getspoc.py
