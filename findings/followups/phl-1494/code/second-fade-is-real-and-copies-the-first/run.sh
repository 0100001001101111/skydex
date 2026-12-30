#!/bin/bash
# run after fetch.sh (about 3 minutes)
export OPENBLAS_NUM_THREADS=1
python3 phot.py
for f in look ana two blue early; do python3 $f.py > $f.txt; done
