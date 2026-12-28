#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python hot.py > hot.txt; python joint.py > joint.txt; python calib.py > calib.txt; python ctl.py > ctl.txt
