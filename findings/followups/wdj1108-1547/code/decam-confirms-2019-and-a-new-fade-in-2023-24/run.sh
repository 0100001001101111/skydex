#!/bin/bash
# run after fetch.sh (about 1 minute)
export OPENBLAS_NUM_THREADS=1
python3 dphot.py; python3 phot.py
for f in dana shape zana zfade; do python3 $f.py > $f.txt; done
