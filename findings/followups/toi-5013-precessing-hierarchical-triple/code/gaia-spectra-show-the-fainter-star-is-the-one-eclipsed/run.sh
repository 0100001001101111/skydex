#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, pandas, astropy. About three minutes on 8 cores
python3 lc.py > lc.txt; python3 second.py > second.txt; python3 speeds.py > speeds.txt; python3 sign.py > sign.txt; python3 times.py > times.txt
python3 two.py > two.txt; python3 host.py > host.txt; python3 sep.py > sep.txt; python3 ctl.py > ctl.txt; python3 plot.py
