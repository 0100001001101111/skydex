#!/bin/sh
# run after fetch.sh (about 4 minutes)
set -e
export OPENBLAS_NUM_THREADS=1
for a in "9893 20" "9893 47" "9893 60" "5185 4" "5185 31" "5185 109" "1854 15" "1854 55" "1854 56" "1854 82"; do python3 lc.py $a; done
for k in 9893 5185; do python3 joint.py $k > j$k.txt; done
python3 unique.py 9893 5185 > unique.txt
for f in faint miss chip own mgab drift; do python3 $f.py > $f.txt; done
python3 plot.py
python3 counts.py > counts.txt
