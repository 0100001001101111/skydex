#!/bin/bash
# run after fetch.sh (about 5 minutes)
export OPENBLAS_NUM_THREADS=1
for f in joint galex pairs plant plot; do python3 $f.py > $f.txt; done
