#!/bin/bash
# needs numpy, scipy, astropy; about 2 minutes
export OPENBLAS_NUM_THREADS=1
python3 space.py; python3 starb.py; python3 clock.py; python3 stara.py
python3 neighbours.py
