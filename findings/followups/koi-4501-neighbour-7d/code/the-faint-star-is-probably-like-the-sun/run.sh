#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas. Under 1 minute
export OPENBLAS_NUM_THREADS=1
python3 star.py > star.txt; python3 dip.py > dip.txt; python3 size.py > size.txt
