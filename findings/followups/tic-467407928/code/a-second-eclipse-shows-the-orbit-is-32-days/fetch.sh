#!/bin/bash
# TESS cutouts, Gaia DR4 single visits and spectra of TIC 467407928; near.csv is the ADQL cone (90 arcsec, G<15) in Gaia DR3 with G, RP and distance
mkdir -p d
for s in 10 11 37 38 64 90 99 100; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=168.350674&dec=-61.403624&y=11&x=11&sector=$s" -o d/tc_467_$s.zip; mkdir -p d/tc_467_$s; python3 -m zipfile -e d/tc_467_$s.zip d/tc_467_$s; done
s=5337225742754940288
get(){ curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o $2; }
get EPOCH_PHOTOMETRY d/EPOCH_PHOTOMETRY_$s.csv
get EPOCH_PARAMETERS_RVS_SINGLE d/EPOCH_PARAMETERS_RVS_SINGLE_$s.csv
get EPOCH_SPECTRUM_RVS d/sp.zip; mkdir -p d/sp_$s; python3 -m zipfile -e d/sp.zip d/sp_$s
