#!/bin/bash
# the added test with the Gaia spectra and ZTF colours: downloads (155 MB, 1 minute), then 1 minute of calculation
export OPENBLAS_NUM_THREADS=2
bash bulk.sh; python3 pool.py; python3 load.py; python3 getztf.py; python3 ell.py; timeout 420 python3 getxp.py   # the last service is slow; we stopped it at 9 control giants
python3 pair.py > pair.txt; python3 signif.py > signif.txt; python3 ztferr.py > ztferr.txt; python3 ztfcol.py > ztfcol.txt
