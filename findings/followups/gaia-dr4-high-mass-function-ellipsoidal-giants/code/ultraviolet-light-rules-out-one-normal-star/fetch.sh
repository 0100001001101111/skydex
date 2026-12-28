#!/bin/sh
# Downloads everything (about 12 MB). Python needs numpy, scipy, astropy, emcee, requests, duckdb, pandas; the model needs gcc.
IDS="5679054763795183616 549479634609573248 4454395141998171008 488102451707284608 4059525989337726976"; L=$(echo $IDS | tr ' ' ','); mkdir -p ep t z
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($L)"
python3 tap.py nss_gaia.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($L)"
python3 ep.py $IDS; python3 rv.py $IDS; python3 ktic.py; sed -i 's/\r//' tic.csv; bash ztf.sh; python3 mk.py
python3 lcget.py 85191140
