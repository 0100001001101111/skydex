#!/bin/bash
# run after fetch.sh (about 1 minute)
export OPENBLAS_NUM_THREADS=1
python3 roche.py > roche.txt; python3 star.py > star.txt; python3 uv.py > uv.txt; python3 hide.py > hide.txt
