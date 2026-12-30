#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 scan.py > scan.txt
python3 plant.py > plant.txt
python3 plant.py 0.65 > plant_faint.txt
python3 single.py > single.txt
python3 table.py > table.txt
