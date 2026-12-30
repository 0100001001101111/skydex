#!/bin/bash
# Gaia and Pan-STARRS field stars, 52 DECam cutouts and 488 ZTF cutouts (about 2 GB in all, 20 minutes)
RA=28.234918; DE=-23.437538
python3 tap.py near.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec,ruwe,phot_variable_flag,distance(ra,dec,$RA,$DE)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($RA,$DE,0.09)) and phot_g_mean_mag<21.2"
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=$RA&dec=$DE&radius=0.09&nDetections.gte=5&pagesize=5000" > ps1.csv
curl -s -G "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci" --data-urlencode "POS=$RA,$DE" -d "ct=csv" > sci.csv
export DECAM_WORK=dw; python3 decam_find.py find; python3 decam_find.py cutouts; python3 cut.py
