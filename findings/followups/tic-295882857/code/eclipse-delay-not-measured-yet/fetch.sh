#!/bin/bash
# TESS pixels and QLP light curves of both stars; Gaia DR4 data of UCAC4 628-101590 and TIC 295882857
mkdir -p t tc ea ep; bash fetchtc.sh; python lcdir.py 99313842 295882857
[ -f tap.py ] || exit 0
L="1870426341519259776 5234558462213543296"
for i in $L; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN (${L// /,})"
python rv.py $L; python ep.py 1870426341519259776
