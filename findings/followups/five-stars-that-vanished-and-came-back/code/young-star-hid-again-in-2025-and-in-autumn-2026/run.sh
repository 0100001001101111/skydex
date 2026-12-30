#!/bin/bash
# run after fetch.sh (about 2 minutes)
export OPENBLAS_NUM_THREADS=1
python3 zphot.py; python3 zana.py > zana.txt; python3 sphot.py; python3 sana.py > sana.txt; python3 where.py > where.txt
