#!/bin/bash
python3 jf.py > jf.txt; python3 plantwd.py > plantwd.txt
for i in 306579232 352644993 202327142 131160986; do for p in qlp tess-spoc; do python3 seis.py $i $p; done; done > seis.txt
python3 final.py > final.txt; python3 space.py > space.txt; python3 ahead.py > ahead.txt
for k in t3236 t8923; do python3 drift.py $k; done > drift.txt
