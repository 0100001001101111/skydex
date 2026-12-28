#!/bin/bash
# Raw Gaia DR4 passes and the catalogue rows of the two stars
mkdir -p ea; L="4274206214370247936 312367065858785024"; I=${L// /,}
for i in $L; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
python tap.py orb.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($I)"
python tap.py mass.csv "SELECT * FROM gaiadr4.nss_masses WHERE source_id IN ($I)"
curl -s -o eem.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
