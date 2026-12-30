#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
for s in false classes match result extra; do python3 $s.py > $s.txt; done
