#!/bin/bash
# needs numpy, scipy; dr3.csv = Gaia DR3 motions of the seven stars
export OPENBLAS_NUM_THREADS=1
python3 joint.py; python3 why.py; python3 planted.py
