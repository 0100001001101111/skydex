#!/bin/bash
# K2 images of campaign 17, TESS sector 91 cutout, Gaia and 2MASS values
mkdir -p tc
curl -sL https://archive.stsci.edu/missions/k2/target_pixel_files/c17/212500000/12000/ktwo212512256-c17_lpd-targ.fits.gz -o tc/k2.fits.gz
curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=202.779038&dec=-12.470131&y=13&x=13&sector=91" -o tc/s91.zip
python3 tap.py kn.csv "select source_id,ra,dec,parallax,pmra,pmdec,phot_g_mean_mag,phot_rp_mean_mag,bp_rp,ruwe from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',202.779038,-12.470131,0.02))"
J="from gaiadr3.gaia_source g join gaiadr3.tmass_psc_xsc_best_neighbour x on x.source_id=g.source_id join gaiadr1.tmass_original_valid t on t.designation=x.original_ext_source_id where"
python3 tap.py tm.csv "select g.source_id,g.parallax,g.parallax_error,g.phot_g_mean_mag,g.bp_rp,g.ruwe,t.j_m,t.h_m,t.ks_m $J g.source_id=3610124216509094528"
python3 tap.py nbx.csv "select g.source_id,g.parallax,g.phot_g_mean_mag,g.bp_rp,g.ruwe,t.ks_m $J g.parallax>28 and g.phot_g_mean_mag between 9 and 15.5 and g.bp_rp between 2.65 and 3.25"
