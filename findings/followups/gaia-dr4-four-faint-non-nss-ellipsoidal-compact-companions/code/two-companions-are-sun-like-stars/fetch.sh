#!/bin/sh
# Downloads everything (about 5 MB). Python needs numpy, scipy, astropy, emcee, requests, duckdb, pandas; the model needs gcc.
IDS="4059904358752983296 4067241124914043008 4172758850638309504 4062725701241034624"; L=$(echo $IDS | tr ' ' ','); mkdir -p ep t z
cp ../../../../code/gaia-dr4-four-faint-non-nss-ellipsoidal-compact-companions/candidates_summary.csv .
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($L)"
python3 tap.py tm.csv "SELECT designation,ra,dec,j_m,h_m,ks_m,ph_qual FROM gaiadr1.tmass_original_valid WHERE 1=CONTAINS(POINT(270.253427,-27.942804),CIRCLE(ra,dec,0.0015))"
python3 ep.py $IDS; python3 rv.py $IDS
python3 lcget.py 89348569 128650927
z(){ curl -s -o z/$1.csv "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$2+$3+0.0005&BAD_CATFLAGS_MASK=32768&FORMAT=csv"; }
z 4067 267.512568 -25.086563; z 4172 273.500709 -6.113261
