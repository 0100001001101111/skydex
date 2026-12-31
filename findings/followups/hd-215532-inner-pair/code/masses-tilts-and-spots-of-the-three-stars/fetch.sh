#!/bin/bash
# Gaia DR4 spectra, speeds (for the times) and positions; the entry's HARPS iron peaks; TESS cutouts
I=6503212194230117760; mkdir -p gp tc ent
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/hd-215532-inner-pair/iron-peaks.csv -o ent/iron-peaks.csv
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_DOUBLE gp/rv2.csv; g EPOCH_SPECTRUM_RVS gp/sp.bin; g EPOCH_ASTROMETRY gp/ast.csv
for s in 1 28 68 95 103 105; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=341.778773&dec=-60.076050&y=11&x=11&sector=$s" -o tc/s$s.zip; done
