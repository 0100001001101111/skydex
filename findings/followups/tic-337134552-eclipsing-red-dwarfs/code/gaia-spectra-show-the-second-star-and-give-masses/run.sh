#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy. About two minutes on 9 cores
for s in sb2 sb2b lc ecl prof; do python3 $s.py > $s.txt; done; python3 plot.py
