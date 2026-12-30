#!/bin/bash
# run after fetch.sh (a few minutes)
export OPENBLAS_NUM_THREADS=1
for v in all loga jit early late even odd; do python3 post.py $v > p_$v.txt; done
python3 postdrift.py > p_drift.txt
for f in axes single light far neigh neigh94 subdwarf cmd spec ztf plot; do python3 $f.py > $f.txt; done
