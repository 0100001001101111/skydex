#!/bin/bash
# Each step takes about a minute or less. Steps that belong to the other star are skipped.
export OPENBLAS_NUM_THREADS=1
for s in cut gt triple mass size gclock same bend scan lag jack; do [ -f $s.py ] && { [ $s != bend ] || [ -f scan.py ]; } && python $s.py > $s.txt; done
