#!/bin/bash
# Runs every test (about 8 minutes)
F="^used\|^extra\|^a1\|^pass\|chi2 ag"
python3 wobf.py > wobf.txt; python3 impplant.py | grep -v "$F" > impplant.txt; (python3 budget.py; python3 budget.py 0.5) | grep -v "$F" > budget.txt
python3 setup2.py > setup2.txt; python3 dip.py 0 --more > dip.txt
for m in compact ms free; do python3 cmp.py 0 $m --more --notess; done > cmp.txt; for m in compact ms free; do python3 cmp.py 0 $m --more; done >> cmp.txt
