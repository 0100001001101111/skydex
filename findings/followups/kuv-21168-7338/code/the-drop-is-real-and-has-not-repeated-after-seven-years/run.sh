#!/bin/bash
# run after fetch.sh (about 1 minute)
export OPENBLAS_NUM_THREADS=1
python3 phot.py
for f in ana field asan extra late; do python3 $f.py > $f.txt; done
