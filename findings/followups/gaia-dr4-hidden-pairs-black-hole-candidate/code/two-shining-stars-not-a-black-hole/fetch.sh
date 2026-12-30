#!/bin/sh
# tables of the entry, Gaia, ZTF, ASAS-SN, TESS, model spectra and filter curves
set -e
mkdir -p src ep lc tess ck filt
U=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/gaia-dr4-hidden-pairs-black-hole-candidate
for f in tess_folded gaia_tic358318526; do curl -s -o src/$f.csv $U/$f.csv; done
curl -s -o ep/EPOCH_PHOTOMETRY.2165325668017028992 "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR4+2165325668017028992"
curl -s -o lc/ztf.json "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra=317.23957082&dec=48.006745621&radius_arcsec=5"
curl -s -o lc/asas.csv "https://asassn-v3.ifa.hawaii.edu/v3/stars/36329378/lc?format=csv"
python3 dlt.py
python3 dlm.py
curl -s -o ck/vega.fits https://archive.stsci.edu/hlsps/reference-atlases/cdbs/calspec/alpha_lyr_stis_011.fits
# magnitudes in sed.py: VizieR V/165 (IGAPS), II/349 (Pan-STARRS), II/246 (2MASS), II/328 (AllWISE), II/370 (XMM optical monitor), Gaia DR4 gaia_source
