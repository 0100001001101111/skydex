#!/bin/bash
# Gaia DR4 speeds, TESS cutouts of nine sectors, and the main-sequence table of E. Mamajek
S=5545453625602237568; mkdir -p gp tc
curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE --data-urlencode "ID=Gaia DR4 $S" -o gp/rv.csv
for s in 7 8 34 35 61 88 109 110 111; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=119.0647&dec=-35.4076&y=11&x=11&sector=$s" -o tc/s$s.zip; done
curl -sL "https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt" -o eem.txt
