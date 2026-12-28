#!/bin/sh
# Downloads everything (about 6 MB). Python needs numpy, scipy, astropy, requests, duckdb, pandas.
A=4892933366168367872; B=4305603185519234816; mkdir -p ea t nb
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($A,$B)"
python3 tap.py masses.csv "SELECT * FROM gaiadr4.nss_masses WHERE source_id IN ($A,$B)"
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
for i in $A $B; do curl -s -m 90 -o ea/$i.csv "$D$i"; done
python3 rv.py $A $B; python3 nbq.py; python3 lcdir.py 178871420
