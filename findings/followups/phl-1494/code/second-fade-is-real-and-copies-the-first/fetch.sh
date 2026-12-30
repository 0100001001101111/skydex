#!/bin/bash
# Gaia stars, ZTF light curves, 341 ZTF image cutouts (about 0.4 GB), Pan-STARRS measurements, Gaia visits (table of the entry)
mkdir -p src; RA=48.950407; DE=-16.755791
python3 tap.py near.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec,ruwe,distance(ra,dec,$RA,$DE)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($RA,$DE,0.25)) and phot_g_mean_mag<20.5"
python3 tap.py blue.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($RA,$DE,4)) and phot_g_mean_mag between 15.5 and 18 and bp_rp<0.1"
curl -s -G "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci" --data-urlencode "POS=$RA,$DE" -d "ct=csv" > sci.csv
curl -s -G "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves" --data-urlencode "POS=CIRCLE $RA $DE 0.0006" -d "FORMAT=csv" > ztf.csv
curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/phl-1494/gaia_dr4_epoch.csv -o src/gaia_dr4_epoch.csv
python3 cut.py; python3 ps1get.py
