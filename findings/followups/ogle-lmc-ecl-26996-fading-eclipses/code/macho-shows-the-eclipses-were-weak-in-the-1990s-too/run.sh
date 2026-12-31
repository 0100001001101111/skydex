#!/bin/bash
# needs numpy, scipy, astropy; 9 cores, about 6 minutes for both stars. bash run.sh 26996 | 01166
export OPENBLAS_NUM_THREADS=1; n=$1
python3 geo.py $n > geo_$n.txt; python3 years.py $n > years_$n.txt; python3 scale.py $n > scale_$n.txt
if [ $n = 26996 ]; then python3 macho.py > macho.txt; python3 omap.py $n > omap.txt; python3 extra.py $n > extra.txt; python3 tess.py 01431 > tess_01431.txt; pl=.5; else pl=.1; fi
(python3 tess.py $n; python3 tess.py $n $pl) > tess_$n.txt
python3 leave.py $n > leave_$n.txt; python3 boot.py $n > boot_$n.txt; python3 nights.py $n > nights_$n.txt; python3 plot.py $n
