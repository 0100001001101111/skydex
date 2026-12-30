#!/bin/bash
# run after fetch.sh (about 5 minutes, most of it orbit.py). Needs numpy, pandas, astropy, emcee; curves.py also rebound 4.4.10
export OPENBLAS_NUM_THREADS=1
python3 lc.py > lc.txt; python3 late.py > late.txt; python3 clean.py > clean.txt; python3 null.py > null.txt; python3 clock.py > clock.txt
python3 orbit.py > orbit.txt; python3 curves.py; python3 asas.py > asas.txt
