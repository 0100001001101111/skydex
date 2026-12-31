#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy, requests
python3 ecl.py > ecl.txt; python3 colour.py > colour.txt; python3 rv.py > rv.txt; python3 rv2.py > rv2.txt; python3 gphot.py > gphot.txt
