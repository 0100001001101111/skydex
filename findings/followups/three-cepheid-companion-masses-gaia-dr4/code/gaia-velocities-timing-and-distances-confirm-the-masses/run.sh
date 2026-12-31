#!/bin/bash
# needs numpy
export OPENBLAS_NUM_THREADS=1
for f in rv dist pos joint ctl table; do python3 $f.py > $f.txt; done
