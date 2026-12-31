#!/bin/bash
# The entry's tables, ASAS-SN and ZTF light curves, Gaia DR4 single passes
mkdir -p ent as zt gp; B=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/k2-tess-13-eclipsing-binaries
for f in catalog targets folded; do curl -s $B/$f.csv -o ent/$f.csv; done; python3 get.py ztf; python3 get.py as; python3 gaia.py
