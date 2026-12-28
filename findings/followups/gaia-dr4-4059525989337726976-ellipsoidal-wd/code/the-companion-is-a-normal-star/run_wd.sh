#!/bin/sh
python3 rvtest.py > rvtest.txt; python3 setup.py > setup.txt; python3 dip.py 4 > dip_wd.txt; python3 colour.py > colour.txt
(for o in "" "--notess"; do for m in compact ms free; do python3 cmp.py 4 $m --more $o; done; done) > compare_wd.txt
for m in compact ms; do python3 cmp.py 4 $m --more --save; done > /dev/null
(python3 plant.py 4 compact compact 1; python3 plant.py 4 compact compact 2; python3 plant.py 4 ms ms 1) > plant_wd.txt
python3 con.py 4 ms --wave --more --seed > masses_wd.txt; python3 points.py
