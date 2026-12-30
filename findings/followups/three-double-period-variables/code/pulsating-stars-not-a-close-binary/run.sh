#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy, requests
python3 tlc.py > tlc.txt; python3 freq.py > freq.txt; python3 modes.py > modes.txt; python3 colour.py > colour.txt; python3 orbit.py > orbit.txt; python3 plot.py
