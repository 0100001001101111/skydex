#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy, requests
python3 scan.py 110 109 88 > scan.txt; python3 repeat.py > repeat.txt; python3 nb.py > nb.txt; python3 dip.py > dip.txt
