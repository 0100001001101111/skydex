#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas. About 2 minutes, ramps.py is the slow part
python3 gaia.py > gaia.txt; python3 event.py > event.txt; python3 ps1.py > ps1.txt; python3 dates.py > dates.txt
python3 ztf.py > ztf.txt; python3 levels.py > levels.txt; python3 winter.py > winter.txt; python3 colour.py > colour.txt; python3 ramps.py > ramps.txt
