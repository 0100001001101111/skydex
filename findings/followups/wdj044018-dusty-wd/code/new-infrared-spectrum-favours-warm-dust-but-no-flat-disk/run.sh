#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy
python3 sed.py > sed.txt; python3 count.py 16.39 14.88 18.13 > count.txt; python3 visits.py > neo.txt
python3 sphot.py; python3 spec.py > spec.txt; python3 extra.py > extra.txt
