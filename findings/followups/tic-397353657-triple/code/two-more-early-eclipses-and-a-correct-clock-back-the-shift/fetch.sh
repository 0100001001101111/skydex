#!/bin/bash
# TESS image cutouts (about 480 MB), ASAS-SN light curve, tables of the entry
mkdir -p tc as src; B=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/tic-397353657-triple
for f in eclipses.csv gaia_transits.csv velocities.csv fit_triple.py diagnostics.json; do curl -s $B/$f -o src/$f; done
for s in 43 44 70 71 1751; do curl -sL -o tc/T_$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=70.794555&dec=17.988363&y=15&x=15&sector=$s"; done
python3 geteb.py
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%203409391356492121216/lc?format=csv" -o as/T.csv
