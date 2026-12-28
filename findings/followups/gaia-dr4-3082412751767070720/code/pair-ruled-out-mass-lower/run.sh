#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python five.py > five.txt; python ratio.py > ratio.txt; python pairs.py > pairs.txt; python sim.py > sim.txt; python rob.py > rob.txt; python ir.py > ir.txt; python scan.py > scan5.txt; python dips.py > dips.txt
