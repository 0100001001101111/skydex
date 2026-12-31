#!/bin/bash
# needs numpy, scipy, astropy
export OPENBLAS_NUM_THREADS=1
for n in 12857 20045; do python3 entry/$n/reproduce.py; python3 timing.py $n; python3 orbit.py $n; python3 limit.py $n; python3 tess.py $n; done
python3 tess.py 12857 .33 .33   # eclipses of 33% planted a quarter of an orbit away
python3 asas.py; python3 clockb.py   # OGLE-LMC-ECL-20045 only
