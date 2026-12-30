#!/bin/bash
# Gaia neighbours, ZTF image lists and light curves, about 800 ZTF and 460 SPHEREx cutouts (about 2 GB, 20 minutes)
I=https://irsa.ipac.caltech.edu
while read n r d; do
 python3 tap.py near_$n.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,pmra,pmdec,parallax,phot_variable_flag,distance(ra,dec,$r,$d)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($r,$d,0.04)) and phot_g_mean_mag<21"
 curl -s -G "$I/ibe/search/ztf/products/sci" --data-urlencode "POS=$r,$d" -d "ct=csv" -o sci_$n.csv
 curl -s "$I/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20$r%20$d%200.0006&BANDNAME=r&FORMAT=csv" -o lc_${n}_r.csv
done < stars.txt
for c in spherex_dr1 spherex_qr3; do curl -s -G "$I/SIA" --data-urlencode "COLLECTION=$c" --data-urlencode "POS=circle 296.58119 24.51309 0.001" -d "RESPONSEFORMAT=CSV" -d MAXREC=5000 -o sia_$c.csv; done
python3 cut.py; python3 sph.py
