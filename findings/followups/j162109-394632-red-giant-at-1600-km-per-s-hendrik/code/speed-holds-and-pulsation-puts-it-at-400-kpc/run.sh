#!/bin/bash
# needs numpy, astropy
export OPENBLAS_NUM_THREADS=1
python3 speed.py; python3 lum.py; python3 pm.py; python3 per.py; python3 pw.py; python3 dist.py
