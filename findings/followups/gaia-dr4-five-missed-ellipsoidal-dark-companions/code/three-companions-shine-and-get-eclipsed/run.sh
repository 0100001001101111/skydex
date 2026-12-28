#!/bin/sh
# Every fit of this follow-up (about 10 minutes on 6 cores)
python3 fold.py > fold.txt; python3 depth.py > depth.txt; python3 model.py; python3 size.py > size.txt
for n in 0 1 2 3 4; do python3 lcfit.py $n free 1 > lc_$n.txt; python3 lcfit.py $n dark 1 > dk_$n.txt; done
for n in 1 2 3; do python3 lcfit.py $n free 600 > mc_$n.txt & done; wait
for n in 1 2 3; do for m in gd ld; do python3 lcfit.py $n free 1 $m > al_${n}_$m.txt; done; for m in dark light; do python3 plant.py $n $m > pl_${n}_$m.txt; done; done
for n in 0 1 2 3 4; do python3 two.py $n > two_$n.txt; done
for k in lc dk mc al pl two; do for f in $(ls ${k}_*.txt); do echo "== $f"; cat $f; done > all_$k.txt; done
