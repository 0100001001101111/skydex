#!/bin/bash
# Dip light of the entry; Kepler-INT Survey (VizieR J/AJ/144/24); Gaia DR3 field; Gaia DR4 row; Gaia Universe Model (first 50,000 model stars within 0.4 degrees)
mkdir -p d entry; curl -s "https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/koi-4501-neighbour-7d/light_around_dips.csv" -o entry/light_around_dips.csv
curl -s "https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/AJ/144/24&-c=295.703616%2043.901400&-c.rm=13&-out=RAJ2000,DEJ2000,Umag,e_Umag,gmag,e_gmag,rmag,e_rmag,imag,e_imag,Hamag,e_Hamag,rcl,icl,gcl&-out.max=30000" -o d/kis.tsv
python3 tap.py d/field.csv "SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,bp_rp,phot_bp_rp_excess_factor,teff_gspphot,logg_gspphot,ag_gspphot FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(295.703616,43.9014,0.22)) AND phot_g_mean_mag<19.6"
python3 tap.py d/g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(295.703618,43.901402,0.004))"
python3 tap.py d/gum4.csv "SELECT * FROM gaiadr4.gum_mw WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(295.703616,43.9014,0.4))"
