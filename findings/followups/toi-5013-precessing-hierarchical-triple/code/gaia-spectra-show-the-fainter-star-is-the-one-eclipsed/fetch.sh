#!/bin/bash
# TESS cutouts of 32 sectors, Gaia DR4 single speeds and spectra, and the entry's eclipse times
I=5221224688997865344; mkdir -p gp tc ent
curl -sL https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/toi-5013-precessing-hierarchical-triple/toi5013_timing_oc.csv -o ent/toi5013_timing_oc.csv
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_SINGLE gp/rv.csv; g EPOCH_SPECTRUM_RVS gp/sp.bin
echo 2 3 5 6 9 11 12 13 29 30 32 33 35 36 37 38 39 61 62 63 64 65 66 69 87 88 89 90 93 96 97 98 | tr ' ' '\n' | xargs -P 8 -I{} curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=123.63284&dec=-72.245003&y=13&x=13&sector={}" -o tc/s{}.zip
