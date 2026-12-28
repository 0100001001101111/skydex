#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python bias.py > bias.txt; python raw.py > raw.txt; python test.py > test.txt
python longp.py > longp.txt
