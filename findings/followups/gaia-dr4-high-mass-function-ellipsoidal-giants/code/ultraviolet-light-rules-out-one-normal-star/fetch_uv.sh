#!/bin/sh
# Ultraviolet data: the target stars and 2,400 normal dwarfs
(head -1 g4.csv; grep -v '^solution_id' g4.csv) > g4x.csv; python3 galex.py g4x.csv
python3 tap.py dw.csv "SELECT TOP 1500 source_id,ra,dec,b,parallax,phot_g_mean_mag,bp_rp,pmra,pmdec FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 11.8 AND 13.6 AND parallax BETWEEN 1.2 AND 6 AND parallax_over_error>40 AND ABS(b)>55 AND bp_rp BETWEEN 0.1 AND 1.0 AND ruwe<1.1 AND phot_g_mean_mag+5*LOG10(parallax/100) BETWEEN 2.6*bp_rp+0.8 AND 3.4*bp_rp+2.6 AND random_index BETWEEN 0 AND 500000000"
python3 tap.py dh.csv "SELECT TOP 900 source_id,ra,dec,b,parallax,phot_g_mean_mag,bp_rp,pmra,pmdec FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 11.5 AND 14 AND parallax BETWEEN 0.5 AND 6 AND parallax_over_error>15 AND ABS(b)>45 AND bp_rp BETWEEN 0.05 AND 0.55 AND ruwe<1.15 AND phot_g_mean_mag+5*LOG10(parallax/100) BETWEEN 2.6*bp_rp+0.6 AND 3.6*bp_rp+2.4"
python3 galex.py dw.csv; python3 galex.py dh.csv
