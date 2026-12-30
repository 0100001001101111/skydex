#!/bin/bash
# run after fetch.sh (about 1 minute)
export OPENBLAS_NUM_THREADS=1
for f in tess ztf shape tide tide2 tide3; do python3 $f.py > $f.txt; done
