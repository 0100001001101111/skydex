#!/bin/bash
# needs numpy, scipy, astropy; about 3 minutes for each star with 9 cores
export OPENBLAS_NUM_THREADS=1
python3 length.py 862 60; python3 length.py 98645 60
