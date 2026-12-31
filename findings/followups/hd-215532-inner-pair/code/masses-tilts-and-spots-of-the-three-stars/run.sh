#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy. About three minutes on 9 cores
python3 run1.py 1 0 b start.txt > gaia_common.txt     # Gaia only, one common line pattern
python3 run1.py 3 0 d start.txt > gaia_free.txt       # Gaia only, three free patterns
python3 run1.py 1 1 e start.txt > both_common.txt     # with the HARPS peaks
python3 run1.py 3 1 f start.txt > both_free.txt
python3 sky.py fit_e.npz .45 > sky_common.txt; python3 sky.py fit_f.npz .45 > sky_free.txt; python3 ctl.py > ctl.txt
for s in 1 28 68 95 103 105; do python3 tess.py $s; done > tess.txt; python3 fold.py > fold.txt; python3 plot.py
