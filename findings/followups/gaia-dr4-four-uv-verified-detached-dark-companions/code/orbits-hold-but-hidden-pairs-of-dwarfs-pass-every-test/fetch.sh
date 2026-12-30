#!/bin/bash
# the entry's own tables, Gaia rows and single visits of the four giants, nearby dwarfs in four fields
mkdir -p ep src; R=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/gaia-dr4-four-uv-verified-detached-dark-companions
for f in catalog.csv galex_control_giants_1707.csv; do curl -s $R/$f -o src/$f; done
I=6322657060506575872,2235815598973332224,2138396115678221440,896314014879563648
python3 tap.py nss.csv "select * from gaiadr4.nss_two_body_orbit where source_id in ($I)"
python3 tap.py gs.csv "select * from gaiadr4.gaia_source where source_id in ($I)"
k=0; for c in 180,60 200,30 30,-60 330,-50; do
python3 tap.py dw$k.csv "select source_id,ra,dec,parallax,pmra,pmdec,phot_g_mean_mag as g,bp_rp from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle($c,8)) and parallax>5 and phot_g_mean_mag between 9 and 14 and bp_rp between 0.5 and 1.6"; k=$((k+1)); done
python3 dl.py
