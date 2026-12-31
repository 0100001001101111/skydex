#!/bin/bash
# needs numpy, scipy, astropy; about 1 minute with 9 cores
export OPENBLAS_NUM_THREADS=1
python3 near.py a 2051293251201400448 16.8 19.3
python3 limits.py a 2051293251201400448 16.8 19.3 6.23 5.48 6
python3 field.py; python3 place.py > place.txt
