#!/bin/sh
# run after fetch.sh (about 10 minutes on nine cores)
set -e
export OPENBLAS_NUM_THREADS=1
for s in verdict k2 ep2 full spocjob per2 mod3 alias2 second ali t4318 dens boot; do python3 $s.py > $s.txt; done
