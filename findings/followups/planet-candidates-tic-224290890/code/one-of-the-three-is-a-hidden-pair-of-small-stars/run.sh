#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy. About 1 minute
export OPENBLAS_NUM_THREADS=1
python3 tess.py > tess.txt; python3 clock.py > clock.txt
for s in colour known limb hidden place gaia_points rv; do python3 $s.py > $s.txt; done
