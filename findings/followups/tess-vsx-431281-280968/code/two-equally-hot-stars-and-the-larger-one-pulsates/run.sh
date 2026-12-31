#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, astropy, pandas. About 3 minutes on 9 cores
python3 lc.py > lc.txt; python3 ecl.py > ecl.txt; python3 four.py > four.txt; python3 wave.py > wave.txt; python3 inside.py > inside.txt
python3 times.py > times.txt; python3 lines.py > lines.txt; python3 two.py > two.txt
