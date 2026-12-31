#!/bin/bash
# needs numpy, scipy; 9 cores
export OPENBLAS_NUM_THREADS=1
python3 pos.py; python3 direct.py; python3 joint.py; python3 light.py; python3 plot.py
