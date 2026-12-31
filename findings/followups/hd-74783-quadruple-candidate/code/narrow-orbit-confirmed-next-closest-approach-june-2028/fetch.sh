#!/bin/bash
# Gaia DR4 speeds and positions of HD 74783 A; TESS cutouts
I=5754165602840413440; mkdir -p gp tc
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_SINGLE gp/rv.csv; g EPOCH_ASTROMETRY gp/ast.csv
for s in 8 34 61 88 99; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=131.470231&dec=-6.966505&y=11&x=11&sector=$s" -o tc/s$s.zip; done
