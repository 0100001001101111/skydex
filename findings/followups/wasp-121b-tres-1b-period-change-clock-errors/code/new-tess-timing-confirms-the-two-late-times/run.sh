#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, astropy, requests
python3 model.py > model.txt; python3 times.py PDCSAP_FLUX; python3 times.py SAP_FLUX
python3 rate.py > rate.txt; python3 match.py > match.txt; python3 tres1.py > tres1.txt; python3 small.py > small.txt; python3 plot.py
