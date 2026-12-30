#!/bin/bash
# SPHEREx cutouts (417 images, 25 minutes), WISE and VHS tables, comparison white dwarfs from Gaia
for c in spherex_dr1 spherex_qr3; do curl -s "https://irsa.ipac.caltech.edu/SIA?COLLECTION=$c&POS=circle+70.076173+-7.749252+0.001&RESPONSEFORMAT=CSV" -o sia_$c.csv; done
python3 sph.py; python3 cw.py; python3 irsa.py; python3 vhs.py
python3 tap.py wdg.csv "SELECT source_id, ra, dec, parallax, pmra, pmdec, phot_g_mean_mag AS g, bp_rp FROM gaiadr3.gaia_source WHERE parallax>12 AND parallax_over_error>30 AND bp_rp BETWEEN 0.36 AND 0.49 AND phot_g_mean_mag+5*log10(parallax/100) BETWEEN 11.8 AND 13.9 AND ruwe<1.3"
python3 wdcal.py; python3 wdvhs.py
