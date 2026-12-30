#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy, and sncosmo for sn.py
python3 vlass.py > vlass.txt; python3 sn.py > sn.txt; python3 wise.py > wise.txt; python3 budget.py > budget.txt
