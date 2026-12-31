#!/bin/bash
# Gaia DR4 single speeds and positions, neighbours, and the main-sequence table of E. Mamajek
I=4202689889291874304; mkdir -p gp
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_SINGLE gp/rv.csv; g EPOCH_ASTROMETRY gp/ast.csv
python3 tap.py nb4.csv "select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',285.9194,-9.3382,0.008))"
curl -sL "https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt" -o eem.txt
