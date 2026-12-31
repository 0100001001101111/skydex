#!/bin/bash
# Gaia DR4 single speeds and spectra of A and B, Gaia orbits, neighbours, TESS cutouts
B=476247968312726144; A=476247246758218112; mkdir -p gp tc
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $2" -o $3; }
g EPOCH_PARAMETERS_RVS_SINGLE $B gp/rvB.csv; g EPOCH_SPECTRUM_RVS $B gp/spB.bin; g EPOCH_PARAMETERS_RVS_SINGLE $A gp/rvA.csv; g EPOCH_SPECTRUM_RVS $A gp/spA.bin
python3 tap.py nss.csv "select * from gaiadr4.nss_two_body_orbit where source_id in ($A,$B)"
W="g.parallax>25 and g.phot_g_mean_mag between 9.5 and 14 and g.phot_bp_mean_mag-g.phot_rp_mean_mag between 2.4 and 2.95"
python3 tap.py nb.csv "select g.source_id,g.ra,g.dec,g.parallax,g.pmra,g.pmdec,g.phot_g_mean_mag,g.phot_bp_mean_mag,g.phot_rp_mean_mag,g.ruwe,g.ipd_gof_harmonic_amplitude,g.ipd_gof_harmonic_phase,g.ipd_frac_multi_peak,g.vbroad,g.vbroad_error,g.radial_velocity,g.radial_velocity_error,g.astrometric_matched_transits from gaiadr3.gaia_source g where $W"
python3 tap.py nbk.csv "select g.source_id,t.j_m,t.h_m,t.ks_m,t.ph_qual from gaiadr3.gaia_source g join gaiadr3.tmass_psc_xsc_best_neighbour x on x.source_id=g.source_id join gaiadr1.tmass_original_valid t on t.designation=x.original_ext_source_id where $W"
for s in 59 73 86; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=68.4866&dec=64.6440&y=15&x=15&sector=$s" -o tc/s$s.zip; done
