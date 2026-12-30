#!/bin/bash
# hot stars nearby (Gaia), tables of the entry, ASAS-SN light curves (about 3 minutes)
mkdir -p src as
python3 tap.py hot.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,phot_variable_flag,distance(ra,dec,71.461488,-38.927269)*3600 as sep from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle(71.461488,-38.927269,4)) and phot_g_mean_mag between 13 and 17 and bp_rp<0.2"
for f in asassn_stars.csv gaia_dr4_epoch.csv; do curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/wdj0445-3855/$f -o src/$f; done
python3 asget.py
