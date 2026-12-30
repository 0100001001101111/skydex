#!/bin/bash
# Gaia and Pan-STARRS field stars, table of the entry, 562 ZTF cutouts, 24 DECam cutouts (about 1 GB in all, 20 minutes)
mkdir -p src; RA=167.200643; DE=-15.799594
python3 tap.py near.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec,ruwe,phot_variable_flag,distance(ra,dec,$RA,$DE)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($RA,$DE,0.09)) and phot_g_mean_mag<20.7"
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=$RA&dec=$DE&radius=0.09&nDetections.gte=5&pagesize=5000" > ps1.csv
curl -s -G "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci" --data-urlencode "POS=$RA,$DE" -d "ct=csv" > sci.csv
curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/wdj1108-1547/epochs.csv -o src/epochs.csv
export DECAM_WORK=dw; python3 decam_find.py find; python3 decam_find.py cutouts; python3 cut.py
