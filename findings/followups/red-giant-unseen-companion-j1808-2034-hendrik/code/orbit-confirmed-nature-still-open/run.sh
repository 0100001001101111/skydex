#!/bin/sh
# run after fetch.sh (about 10 minutes on nine cores; needs gcc)
set -e
export OPENBLAS_NUM_THREADS=1
for s in orbit joint when waves ctlsum blue xp img; do python3 $s.py > $s.txt; done
for m in dark one two; do python3 weigh.py $m full > w_${m}_full.txt; done
for v in fullcool fullhot; do for m in dark two; do python3 weigh.py $m $v > w_${m}_$v.txt; done; done
for s in sim light dip; do python3 $s.py > $s.txt; done
python3 plot.py dark
