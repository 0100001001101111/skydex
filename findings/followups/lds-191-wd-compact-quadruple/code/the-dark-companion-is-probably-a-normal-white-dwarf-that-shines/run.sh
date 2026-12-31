#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, pandas. About three minutes on 8 cores
python3 sky.py > sky.txt; python3 ctl.py > ctl.txt; python3 da.py > da.txt; python3 light.py > light.txt
python3 pair.py > pair.txt; python3 two.py > two.txt; python3 pairc.py > pairc.txt; python3 twoc.py > twoc.txt; python3 plot.py
