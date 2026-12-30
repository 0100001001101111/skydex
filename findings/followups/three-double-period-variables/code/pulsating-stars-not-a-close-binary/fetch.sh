#!/bin/bash
# ZTF light curves, TESS cutouts (17 files), Gaia DR4 values, and the ZTF variable star catalogue of Chen et al. 2020 (64 MB)
mkdir -p tc chen; python3 get.py; python3 get.py ztf
python3 tap.py dr4.csv "SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag AS g,phot_bp_mean_mag AS bp,phot_rp_mean_mag AS rp,ruwe FROM gaiadr4.gaia_source WHERE source_id IN (4607515265883359360,858872414137849088,4567959338644464640)"
curl -sL https://zenodo.org/api/records/3886372/files/Table2.txt.zip/content -o chen/t2.zip
