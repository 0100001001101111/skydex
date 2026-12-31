#!/bin/bash
# Pieces of nine public Hubble images around the star, and Gaia's stars there
mkdir -p d
for f in j92c55020 j92c55010 jbxg06020 ibc602v9q ibwb07f1q iexu12030 iexu12040 if7g15030 if7g15040; do echo ${f}_drc.fits; done | xargs -P 5 -I{} python3 cut.py 290.189179 37.790937 a {}
python3 tap.py d/gaia.csv "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE DISTANCE(POINT(290.189179,37.790937),POINT(ra,dec))<0.0105"
python3 tap.py d/dr4.csv "SELECT source_id,ra,dec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE DISTANCE(POINT(290.189179,37.790937),POINT(ra,dec))<0.0046"
