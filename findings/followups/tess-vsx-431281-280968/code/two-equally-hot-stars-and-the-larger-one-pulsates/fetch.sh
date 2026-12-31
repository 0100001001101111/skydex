#!/bin/bash
# Gaia DR4 single speeds, brightness and spectra of TIC 463343422, TESS cutouts, and the ground data of the entry
mkdir -p gp tc entry; I=5355183241504224000
g(){ curl -s -G https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o gp/$2; }
g EPOCH_PARAMETERS_RVS_SINGLE rv.csv; g EPOCH_PHOTOMETRY ph.csv; g EPOCH_SPECTRUM_RVS sp.zip
for s in 10 37 63 64 90 111; do curl -s -L "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=153.633153&dec=-55.402237&y=11&x=11&sector=$s" -o tc/s$s.zip; done
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tess-vsx-431281-280968/ground.csv -o entry/ground.csv
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o eem.txt
