#!/bin/bash
# needs numpy, scipy, astropy; about 15 minutes with 9 cores
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bash fetch.sh; bash fetch_tess.sh; bash fetch_gaia.sh
for k in 005544450 006198256; do for f in PDC SAP; do python3 gp.py $k $f; python3 test.py $k $f; done; python3 blind.py $k PDC; done
python3 extra.py; python3 rv.py; python3 clock.py; python3 tess.py 3226; python3 tess.py 7770
