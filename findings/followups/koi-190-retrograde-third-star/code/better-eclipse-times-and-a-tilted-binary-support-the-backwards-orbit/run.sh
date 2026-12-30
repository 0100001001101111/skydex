#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy, matplotlib; nb.py, fit.py, mc.py, alt.py, tilt.py, check.py also rebound 4.4.10 and emcee
export OPENBLAS_NUM_THREADS=1
python3 times.py > times.txt; python3 why.py > why.txt; python3 sap.py > sap.txt; python3 resid.py > resid.txt   # eclipse times
python3 drift.py > drift.txt; python3 tess.py > tess.txt; python3 geom.py > geom.txt                              # shape
python3 alt.py > alt.txt; python3 fit.py 1 90; (python3 mc.py forward 1100; python3 mc.py backward 1100) > mc.txt; python3 check.py > check.txt; python3 tilt.py > tilt.txt
