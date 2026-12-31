#!/bin/bash
# needs numpy, scipy, astropy
export OPENBLAS_NUM_THREADS=1
python3 tess.py; python3 model.py; python3 lines.py -.0741 .321; python3 masses.py; python3 final.py
