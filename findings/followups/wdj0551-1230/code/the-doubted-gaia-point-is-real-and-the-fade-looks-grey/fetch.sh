#!/bin/bash
# Gaia DR4 passes of the white dwarf and 55 comparison stars (cmp.csv), and the entry's table
mkdir -p ent; curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/wdj0551-1230/epochs.csv -o ent/epochs.csv
python3 gaia.py 2998557775919008384 $(tail -n +2 cmp.csv | cut -d, -f1)
