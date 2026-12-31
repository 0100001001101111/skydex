#!/bin/bash
# needs numpy; runs on 9 cores
export OPENBLAS_NUM_THREADS=1
python3 nb2.py; python3 ps1.py; python3 pull.py; python3 ztfpos.py g r; python3 late.py; python3 mkground.py
AGIS=1 python3 orbit.py agis 0 0; AGIS=1 python3 orbit.py agisno 0 2014.909; python3 orbit.py gaia 0 0; LOOSE=.3 python3 orbit.py loose3 0 0; python3 orbit.py no14909 0 2014.909
python3 orbit.py joint 1 0; python3 orbit.py all 3 0; CUT="y<2025" python3 orbit.py no2025 3 0; CUT="s!=1" python3 orbit.py nops1 3 0
CUT="s!=3" python3 orbit.py onlyg 3 0; CUT="s!=2" python3 orbit.py onlyr 3 0; AGIS=1 python3 orbit.py allagis 3 0
python3 longp.py; python3 trend.py; python3 rv.py; python3 planted.py light; python3 planted.py heavy; python3 planted2.py; python3 plot.py
