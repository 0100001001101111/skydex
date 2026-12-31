#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, astropy, pandas. Less than a minute on 9 cores
python3 joint74.py > joint74.txt; python3 ctl74.py > ctl74.txt; python3 far.py > far.txt
for s in 8 34 61 88 99; do python3 tess.py $s; done > tess.txt; python3 per.py > per.txt
