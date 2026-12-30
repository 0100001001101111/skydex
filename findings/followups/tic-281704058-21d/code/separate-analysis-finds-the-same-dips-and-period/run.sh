#!/bin/bash
# run after fetch.sh (a few minutes; needs gcc)
export OPENBLAS_NUM_THREADS=1
cp fold_c.txt fold.c; gcc -O3 -march=native -shared -fPIC -o fold.so fold.c -lm
python3 lc.py T > lc_T.txt; python3 lc.py A B C D E > lc_comp.txt; python3 comb.py > comb.txt; python3 length.py > length.txt; python3 halves.py T > halves.txt; python3 search.py T > search.txt
