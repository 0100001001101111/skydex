#!/bin/sh
# run after fetch.sh (about 3 minutes; wise, wisen and dates read online archives)
set -e
export OPENBLAS_NUM_THREADS=1
for s in flux2 control near lowr wise wisen dates; do python3 $s.py > $s.txt; done
