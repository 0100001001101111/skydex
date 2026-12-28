#!/bin/bash
# Data: Gaia DR4 passes, speeds, tables; TIC numbers and TESS light curves; comparison stars with 2MASS
mkdir -p ea t
L="3138415654972991488 345412574298262656 3082412751767070720 4798783250633738496 1874164131285937408"; I=${L// /,}
for i in $L; do echo "star_$i $i"; curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done > list.txt
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
python tap.py mass.csv "SELECT * FROM gaiadr4.nss_masses WHERE source_id IN ($I)"
python tap.py orb.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($I)"
python rv.py $L
python vtic.py
python lcdir.py $(tail -n +2 tic.csv | cut -d, -f2)
Q="SELECT TOP 40000 g.source_id,g.phot_g_mean_mag AS g,g.bp_rp,g.parallax,g.ag_gspphot AS ag,g.logg_gspphot AS logg,t.j_m,t.h_m,t.ks_m,t.ks_msigcom AS ek,t.ph_qual FROM gaiadr3.gaia_source AS g JOIN gaiadr3.tmass_psc_xsc_best_neighbour AS x ON x.source_id=g.source_id JOIN gaiadr1.tmass_original_valid AS t ON t.designation=x.original_ext_source_id WHERE g.ruwe<1.2 AND g.ipd_frac_multi_peak=0"
python tap.py col.csv "$Q AND g.phot_g_mean_mag BETWEEN 10.5 AND 13 AND g.bp_rp BETWEEN 0.4 AND 1.7 AND g.parallax BETWEEN 0.9 AND 5 AND g.rv_amplitude_robust<4 AND ABS(g.b)>15 AND g.random_index<150000000"
python tap.py col2.csv "$Q AND g.phot_g_mean_mag BETWEEN 9.5 AND 12.5 AND g.bp_rp BETWEEN 0.47 AND 0.71 AND g.parallax BETWEEN 1.2 AND 5 AND g.rv_amplitude_robust<6 AND ABS(g.b)>12 AND g.random_index<900000000"
curl -s -o eem.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python lcdir.py 123192192 25800080 25800046 25800035 25873213 25795725 25795767 123192220
python tap.py nb.csv "SELECT source_id,ra,dec,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE phot_g_mean_mag<15.5 AND 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',118.99149,-0.877808,0.03))"
