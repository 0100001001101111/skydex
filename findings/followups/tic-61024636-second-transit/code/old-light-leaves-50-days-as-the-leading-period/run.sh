#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, pandas, astropy. About 6 minutes on 9 cores
export OPENBLAS_NUM_THREADS=1
python3 light.py TAMFLUX2 4 > light.txt; python3 shape.py > shape.txt; python3 test.py > test.txt; python3 asas.py > asas.txt; python3 joint.py > joint.txt
python3 cal.py > cal.txt; python3 truth.py > truth.txt; python3 chance.py > chance.txt; python3 timing.py > timing.txt; python3 dates.py > dates.txt; PY=python3 bash settings.sh
