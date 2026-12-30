#!/bin/bash
# about 350 SDSS spectra with all single exposures (300 MB), ZTF light curves, table of the entry
mkdir -p sp; python3 getlist.py; python3 getsp.py; python3 getsp2.py
curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/sdss-j152808-213846/exposures.csv > exposures.csv
for b in g r i; do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20232.034180%2021.646378%200.0005&BANDNAME=$b&BAD_CATFLAGS_MASK=32768&FORMAT=csv" > z_$b.csv; done
