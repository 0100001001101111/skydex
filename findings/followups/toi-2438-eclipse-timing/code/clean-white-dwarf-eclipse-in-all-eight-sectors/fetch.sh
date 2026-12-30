#!/bin/bash
# eight TESS cutouts (0.4 GB), Gaia readings of both stars, Gaia data of the field
mkdir -p ep good
for s in 4 5 31 32 98 106 107 108; do bash getone.sh 4871 68.226912 -32.887095 $s & done; wait
python3 gz.py
python3 tap.py star.csv "select source_id,phot_g_mean_mag as g,phot_bp_mean_mag as bp,phot_rp_mean_mag as rp,parallax,parallax_error,pmra,pmdec from gaiadr4.gaia_source where source_id in (4871521270570577152,4871521270570577024)"
python3 tap.py field.csv "select source_id,phot_g_mean_mag as g,parallax,pmra,pmdec,distance(ra,dec,68.226912,-32.887095) as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle(68.226912,-32.887095,1.5)) and parallax between 2.8 and 4.0 and abs(pmra-33.65)<3 and abs(pmdec-46.35)<3"
