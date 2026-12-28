#!/bin/sh
python3 rvtest.py > rvtest.txt; python3 setup.py > setup.txt; for n in 0 1 2 3; do python3 dip.py $n --notess; done > dip_four.txt
for n in 0 1 2 3; do for m in compact ms; do python3 cmp.py $n $m --more --notess; done; done > compare_four.txt
for m in compact ms; do python3 cmp.py 0 $m --more --notess --save; done > /dev/null
(python3 plant.py 0 compact compact 1 --notess; python3 plant.py 0 compact compact 2 --notess; python3 plant.py 0 ms ms 1 --notess) > plant_four.txt
python3 uv.py > uv.txt
