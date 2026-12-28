#!/bin/sh
# Every fit of this follow-up (about 40 minutes one after the other; the parts can run side by side)
python3 rvtest.py > rvtest.txt; python3 setup.py > setup.txt; python3 mk.py; python3 colour.py > colour.txt
for n in 0 1 2 3; do python3 dip.py $n; done > dip.txt
for n in 0 1 2 3; do for m in compact ms free; do python3 cmp.py $n $m --more; done; done > compare.txt
for n in 1 2; do for m in compact ms; do python3 cmp.py $n $m --more --save; done; done > /dev/null
for n in 1 2; do python3 plant.py $n compact compact 1; python3 plant.py $n compact compact 2; python3 plant.py $n ms ms 1; done > plant.txt
(python3 con.py 0 free --wave --more --notess; python3 con.py 1 ms --wave --more; python3 con.py 2 ms --wave --more; python3 con.py 3 free --wave --more) > masses.txt
python3 points.py > next.txt
