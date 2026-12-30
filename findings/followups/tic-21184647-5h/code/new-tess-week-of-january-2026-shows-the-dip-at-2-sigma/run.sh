#!/bin/bash
# run after fetch.sh (about 1 minute)
export OPENBLAS_NUM_THREADS=1
(cd theirs; python3 ../src/make_light_curve.py ../x)
for f in their_test own week cover; do python3 $f.py > $f.txt; done
