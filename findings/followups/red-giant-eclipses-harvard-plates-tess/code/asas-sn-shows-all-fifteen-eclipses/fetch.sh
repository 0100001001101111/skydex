#!/bin/bash
# The entry's three tables, and the ASAS-SN V3 light curves of the 15 stars
mkdir -p ent as; B=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/red-giant-eclipses-harvard-plates-tess
for f in catalog plates tess; do curl -s $B/$f.csv -o ent/rg_$f.csv; done; python3 asget.py
