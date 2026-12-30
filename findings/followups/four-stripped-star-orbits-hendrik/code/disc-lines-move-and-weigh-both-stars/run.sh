#!/bin/sh
# run after fetch.sh (about 12 minutes on nine cores)
set -e
export OPENBLAS_NUM_THREADS=1
rm -f two.txt
for s in SS406 LS1324 TYC6558 TYC9028; do python3 two.py $s >> two.txt; done
for s in SS406 LS1324 TYC6558 TYC9028; do python3 two.py $s noca >> two.txt; done
for s in boot vis orbit1 phot; do python3 $s.py > $s.txt; done
python3 plot.py
