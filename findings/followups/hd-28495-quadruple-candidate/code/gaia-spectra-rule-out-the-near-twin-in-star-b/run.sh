#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy. About two minutes on 9 cores
# specA.py is spec.py for star A; share_flip.py is share.py with the orbit turned round by 180 degrees
for s in spec ctlA two share share_flip swing jack height; do python3 $s.py > $s.txt; done
python3 tess.py 59 73 86 > tess.txt; python3 plot.py
