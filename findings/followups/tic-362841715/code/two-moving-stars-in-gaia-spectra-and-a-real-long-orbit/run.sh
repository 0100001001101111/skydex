#!/bin/bash
# needs numpy, astropy; 9 cores
export OPENBLAS_NUM_THREADS=1
python3 times.py; python3 orbit.py; python3 flank.py; python3 compare.py; python3 angles.py; python3 lines.py .0088 0; python3 masses.py; python3 outer.py
