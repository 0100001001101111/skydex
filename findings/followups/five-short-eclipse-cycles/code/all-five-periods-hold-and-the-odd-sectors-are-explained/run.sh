#!/bin/bash
# run after fetch.sh (about 6 minutes on nine cores)
export OPENBLAS_NUM_THREADS=1
awk '{print $1,$4}' sectors.txt | xargs -P 9 -L 1 python3 lc.py      # stops with an error for 6003 sector 65: that cutout is blank
python3 chip.py > chip.txt
for k in 6003 5579 5919 2101 4728; do python3 clock.py $k > c_$k.txt & done; wait
for k in 6003 5579 5919 2101 4728; do python3 times.py $k > t_$k.txt & done; wait
cat c_*.txt > clock.txt; cat t_*.txt > times.txt
python3 rivals.py > rivals.txt; python3 gfold.py > gfold.txt; python3 plot.py
