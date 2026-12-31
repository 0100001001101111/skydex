#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, pandas, astropy
python3 rv.py > rv.txt; python3 tess.py > tess.txt; python3 wrong.py > wrong.txt; python3 plant.py > plant.txt; python3 model.py > model.txt
