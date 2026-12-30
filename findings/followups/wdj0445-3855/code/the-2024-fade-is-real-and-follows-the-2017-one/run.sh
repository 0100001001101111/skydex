#!/bin/bash
# run after fetch.sh (under 1 minute)
export OPENBLAS_NUM_THREADS=1
for f in asan lag copy2; do python3 $f.py > $f.txt; done
