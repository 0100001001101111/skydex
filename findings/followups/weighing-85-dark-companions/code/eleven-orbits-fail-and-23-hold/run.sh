#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
for s in vel ecc sky light half half2 pair5340 tdip; do python3 $s.py > $s.txt; done
