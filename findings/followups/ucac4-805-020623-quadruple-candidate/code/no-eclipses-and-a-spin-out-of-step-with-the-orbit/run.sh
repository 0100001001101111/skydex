#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy. About two minutes on 7 cores
for s in 14 20 21 40 41 47 74; do python3 tess.py $s; done > tess.txt
for s in inner ecl spin; do python3 $s.py > $s.txt; done; python3 plot.py
