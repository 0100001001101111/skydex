#!/bin/sh
# run after fetch.sh (about 6 minutes on nine cores)
set -e
export OPENBLAS_NUM_THREADS=1
gcc -x c -O3 -march=native -ffast-math -o bls bls_c.txt -lm
for s in 2 29 69 96 106 107; do python3 maps.py $s & done; wait
for s in 2 29 69 96 106 107; do python3 maps.py $s plant & done; wait
for i in 0 1 2 3 4 5 6 7 8; do python3 blind.py $(python3 -c "print(round(.1+.1*$i,2), round(.2+.1*$i,2))") p$i & done; wait
for f in scale dip more centre unused plant gaia nights rival; do python3 $f.py > $f.txt; done
python3 blindsum.py > blind.txt
python3 plot.py
