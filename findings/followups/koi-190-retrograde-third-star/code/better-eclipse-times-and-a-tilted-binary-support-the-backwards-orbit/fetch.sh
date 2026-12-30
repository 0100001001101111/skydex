#!/bin/bash
# Kepler light curves of KIC 5771719 (120 MB), TESS light curves (6 MB) and image cutouts (125 MB), eclipse times of the entry
mkdir -p src kep lc2 tc; for f in eclipse_times.csv mcmc_summary.json; do curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/koi-190-retrograde-third-star/$f -o src/$f; done
python3 getkep.py; python3 getspoc.py; python3 gettc.py
