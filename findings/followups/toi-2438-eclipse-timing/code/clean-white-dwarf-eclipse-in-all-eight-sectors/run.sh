#!/bin/bash
# run after fetch.sh (about 2 minutes)
export OPENBLAS_NUM_THREADS=1
for s in 4 5 31 32 98 106 107 108; do python3 lc.py 4871 $s; done
for f in chip times fit stars; do python3 $f.py > $f.txt; done
python3 plot.py
