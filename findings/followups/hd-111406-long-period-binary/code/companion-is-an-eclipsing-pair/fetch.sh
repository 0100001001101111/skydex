#!/bin/sh
# Downloads everything (about 8 MB). Python needs numpy, scipy, astropy, requests, duckdb, pandas. The Tycho-2 and Gaia DR3 positions are written in wide.py as a mean motion.
A=6074860468564385664; B=4036779189683557376; mkdir -p ea ep t nb
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($A,$B)"
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
for i in $A $B; do curl -s -m 90 -o ea/$i.csv "$D$i"; done
python3 rv.py $A $B; python3 ep.py $A; python3 nbq.py; python3 lcdir.py 165591132 246220295
