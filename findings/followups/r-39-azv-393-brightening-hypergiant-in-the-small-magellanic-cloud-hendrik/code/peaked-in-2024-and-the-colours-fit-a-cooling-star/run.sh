#!/bin/bash
# needs numpy, astropy
export OPENBLAS_NUM_THREADS=1
python3 asas.py; python3 cool.py; python3 startype.py; python3 change.py
