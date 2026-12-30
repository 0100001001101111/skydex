#!/bin/bash
# light curves of the white dwarf (ztf.csv) and two neighbours, Gaia stars, small cutouts of 354 images, 124 full star lists (about 0.2 GB)
U=https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves
curl -s -G $U --data-urlencode "POS=CIRCLE 39.813293 26.935546 0.0006" -d "FORMAT=csv" > ztf.csv
curl -s -G $U --data-urlencode "POS=CIRCLE 39.817783 26.922212 0.0005" -d "FORMAT=csv" > nA.csv
curl -s -G $U --data-urlencode "POS=CIRCLE 39.826759 26.941092 0.0005" -d "FORMAT=csv" > nB.csv
python3 tap.py near.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec,ruwe,distance(ra,dec,39.813293,26.935546)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle(39.813293,26.935546,0.25)) and phot_g_mean_mag<20.5"
python3 tap.py blue.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,pmra,pmdec from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle(39.813293,26.935546,4)) and phot_g_mean_mag between 15.5 and 18.3 and bp_rp<0.25"
curl -s -G "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci" --data-urlencode "POS=39.813293,26.935546" --data-urlencode "WHERE=obsjd>2460390 AND obsjd<2461100" -d "ct=csv" > sci.csv
python3 cut.py; python3 cats.py
