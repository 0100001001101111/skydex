#!/bin/sh
# Downloads everything (about 17 MB). Python needs numpy, scipy, astropy, requests, duckdb, pandas. The HGCA values (Brandt 2021) are written in wide.py.
A=5500641276860579072; B=470429112263179520; mkdir -p ea t nb
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($A,$B)"
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
for i in $A $B; do curl -s -m 90 -o ea/$i.csv "$D$i"; done
python3 rv.py $A $B; python3 nbq.py; python3 lcdir.py 238926625
