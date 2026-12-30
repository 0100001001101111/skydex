#!/bin/bash
# run after fetch.sh. Needs numpy, pandas, astropy; predict.py and holdout.py also rebound 4.4.10 and emcee
export OPENBLAS_NUM_THREADS=1
python3 cover.py > cover.txt; python3 times.py > times.txt; python3 predict.py; python3 settings.py > settings.txt; python3 depth.py > depth.txt
python3 spoc.py > spoc.txt; python3 blind3.py > blind3.txt; python3 smooth.py > smooth.txt
python3 holdout.py 420 > holdout.txt   # 7 minutes on 9 cores
