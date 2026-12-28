#!/bin/sh
# Downloads everything (about 6 MB). Python needs numpy, scipy, astropy, emcee, requests, duckdb, pandas; the light-curve model needs gcc.
IDS="159946613624145408 5923703183421288064 6012744383779376640"; L=$(echo $IDS | tr ' ' ','); mkdir -p ea ep t z nb
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($L)"
python3 tap.py masses.csv "SELECT * FROM gaiadr4.nss_masses WHERE source_id IN ($L)"
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
for i in $IDS; do curl -s -m 90 -o ea/$i.csv "$D$i"; done
python3 ep.py $IDS; python3 rv.py $IDS; python3 nbq.py
python3 ktic.py; sed -i "s/\r//" tic.csv; bash ztf.sh; python3 lcget.py 96427382
