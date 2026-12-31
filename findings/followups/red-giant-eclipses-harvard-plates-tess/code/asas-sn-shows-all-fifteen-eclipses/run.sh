#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, pandas, requests
python3 ecl.py > ecl.txt; python3 fit.py > fit.txt; python3 oc.py > oc.txt; python3 plates.py > plates.txt; python3 check.py > check.txt; python3 plot.py
