#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, pandas. About three minutes on 8 cores
python3 rv.py > rv.txt; python3 sky.py > sky.txt; python3 joint.py > joint.txt; python3 control.py > control.txt; python3 mass.py > mass.txt; python3 plot.py > plot.txt
