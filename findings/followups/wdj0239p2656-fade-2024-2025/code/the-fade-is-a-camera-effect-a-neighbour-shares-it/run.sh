#!/bin/bash
# run after fetch.sh (about 2 minutes)
export OPENBLAS_NUM_THREADS=1
python3 place.py > place.txt; python3 phot.py
for f in pairlc ana shape blue spot; do python3 $f.py > $f.txt; done
