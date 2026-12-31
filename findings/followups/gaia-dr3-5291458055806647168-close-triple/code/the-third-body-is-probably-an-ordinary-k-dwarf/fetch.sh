#!/bin/bash
# TESS cutouts, Gaia DR4 passes, the entry's own files, the main-sequence table of E. Mamajek, neighbours from Gaia and 2MASS
I=5291458055806647168; mkdir -p gp tc ent ast; R=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/gaia-dr3-$I-close-triple
for f in eclipse_times.csv three_body_fit.json three_body_model.c; do curl -sL $R/$f -o ent/$f; done
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PHOTOMETRY gp/ph.csv; g EPOCH_PARAMETERS_RVS_SINGLE gp/rv.csv; g EPOCH_ASTROMETRY ast/EPOCH_ASTROMETRY.$I
for s in 7 8 9 10 35 36 37 61 62 63 64 88 89 90 95; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=121.042507&dec=-59.417229&y=11&x=11&sector=$s" -o tc/s$s.zip; done
curl -sL "https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt" -o eem.txt
python3 tap.py nb2.csv "select g.source_id,g.ra,g.dec,g.parallax,g.parallax_error,g.phot_g_mean_mag,g.bp_rp,g.ruwe,g.non_single_star,t.j_m,t.h_m,t.ks_m,t.ks_msigcom from gaiadr3.gaia_source as g join gaiadr3.tmass_psc_xsc_best_neighbour as x on g.source_id=x.source_id join gaiadr1.tmass_original_valid as t on t.designation=x.original_ext_source_id where 1=contains(point('ICRS',g.ra,g.dec),circle('ICRS',121.042507,-59.417229,1.5)) and g.parallax between 1.1 and 1.5 and g.parallax_error<0.04 and g.phot_g_mean_mag<16.6 and g.bp_rp between 0.9 and 2.1"
