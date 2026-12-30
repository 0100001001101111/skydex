#!/bin/bash
# Gaia stars, ZTF light curves, ZTF image cutouts (about 0.2 GB, about 10 minutes), ASAS-SN light curves
mkdir -p src; RA=319.219453; DE=73.844526; RAW=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/kuv-21168-7338
Q="select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec,ruwe,distance(ra,dec,$RA,$DE)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($RA,$DE"
python3 tap.py near.csv "$Q,0.2)) and phot_g_mean_mag<20.5"
python3 tap.py blue.csv "$Q,4)) and phot_g_mean_mag between 13 and 17 and bp_rp<0.2"
curl -s -G "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci" --data-urlencode "POS=$RA,$DE" -d "ct=csv" > sci.csv
curl -s -G "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves" --data-urlencode "POS=CIRCLE $RA $DE 0.0006" -d "FORMAT=csv" > ztf.csv
curl -s $RAW/asassn_stars.csv -o src/asassn_stars.csv
mkdir -p as; python3 cut.py; python3 asget.py
