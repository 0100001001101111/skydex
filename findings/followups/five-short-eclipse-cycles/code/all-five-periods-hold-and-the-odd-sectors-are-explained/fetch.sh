#!/bin/bash
# the entry's star list, Gaia readings, and 40 TESS cutouts (1.7 GB)
set -e
mkdir -p src ep tc
curl -sf -o src/catalog.csv https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/five-short-eclipse-cycles/catalog.csv
tail -n +2 src/catalog.csv | awk -F, '{print $1,$2,$3}' > stars.txt
while read id ra de; do for s in $(curl -s "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=$ra&dec=$de" | grep -o 'sectorName":"[^"]*' | cut -d'"' -f3 | cut -c7-10); do echo ${id:0:4} $ra $de $((10#$s)); done; done < stars.txt > sectors.txt
xargs -P 8 -L 1 bash getone.sh < sectors.txt
python3 gz.py
