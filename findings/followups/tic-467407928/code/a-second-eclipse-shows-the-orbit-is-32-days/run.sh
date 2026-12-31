#!/bin/bash
# needs numpy, scipy, astropy; velocities.csv is the entry's own table
export OPENBLAS_NUM_THREADS=1
python3 tess.py; python3 second.py; python3 gaiac.py; python3 model.py; python3 range.py; python3 final.py; python3 speeds.py; python3 lines.py -.0164 .534
