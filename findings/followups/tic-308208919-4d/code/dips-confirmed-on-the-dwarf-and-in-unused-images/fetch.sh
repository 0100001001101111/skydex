#!/bin/sh
# TESS image cutouts (1.1 GB), Gaia neighbours, Gaia epoch photometry of the dwarf and of similar dwarfs, light curves of the entry
set -e
bash gettc.sh
python3 tap.py field.csv "select source_id,ra,dec,phot_g_mean_mag as g,phot_rp_mean_mag as rp,bp_rp from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle(7.542088,-34.449942,0.13)) and phot_rp_mean_mag<18"
i=1
for r in "0 and 20" "20 and 40" "40 and 60" "330 and 350"; do
  python3 tap.py peers$i.csv "select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax from gaiadr4.gaia_source where ra between $r and dec between -45 and -20 and phot_g_mean_mag between 17.6 and 18.2 and bp_rp between 3.7 and 5 and parallax>8"; i=$((i+1))
done
python3 ep.py
mkdir -p src
for s in 002 029 069 096 106 107; do curl -sf -o src/light_curve_s$s.csv https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/tic-308208919-4d/light_curve_s$s.csv; done
