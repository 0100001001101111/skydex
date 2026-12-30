#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
for s in second sec2 tess shape sed mass plot; do python3 $s.py > $s.txt; done
