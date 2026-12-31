#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, astropy, pandas. Less than a minute
python3 fitC.py > fitC.txt; python3 outer.py > outer.txt; python3 faint.py > faint.txt; python3 spin.py > spin.txt; python3 small.py > small.txt
