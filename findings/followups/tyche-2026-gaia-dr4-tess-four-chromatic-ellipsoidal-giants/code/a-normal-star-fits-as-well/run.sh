#!/bin/sh
# Every fit of this follow-up (about 30 minutes one after the other; the parts can run side by side)
python3 fold.py > fold.txt; python3 radius.py > radius.txt; python3 colour.py > colour.txt; python3 res0.py > res0.txt
for n in 0 1 2 3; do python3 con.py $n free --wave; done > masses.txt
for n in 0 1 2 3; do python3 con.py $n free; done > masses_no_extra_waves.txt
for n in 0 1 2 3; do for m in ms compact; do python3 cmp.py $n $m; done; done > compare.txt
for n in 0 1 2 3; do for m in ms compact; do python3 cmp.py $n $m 1.16; done; done > compare_entry_distance.txt
cd ctl; python3 colour.py --mask > ../colour_control.txt
for n in 1 2 3; do python3 con.py $n free --wave --mask; done > ../masses_control.txt
for n in 1 2 3; do for m in ms compact; do python3 cmp.py $n $m --mask; done; done > ../compare_control.txt
