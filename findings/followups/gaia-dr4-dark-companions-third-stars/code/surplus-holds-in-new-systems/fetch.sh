#!/bin/sh
# tables of the entry, list of refuted orbits, Gaia orbits, neighbours (about 40 minutes)
set -e
mkdir -p src li orb nb
U=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings
for f in strict_list looser_orbits; do curl -s -o src/$f.csv $U/code/gaia-dr4-dark-companions-third-stars/$f.csv; done
curl -s -o src/main_sequence.csv $U/code/weighing-85-dark-companions/main_sequence.csv
for f in refuted refuted_wider dark_companions; do curl -s -o li/$f.csv $U/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/$f.csv; done
python3 orbits.py
python3 match.py > match.txt
python3 nb.py
cp hosts.csv hosts_main.csv
python3 hidhosts.py
python3 nb.py
cp hosts_main.csv hosts.csv
