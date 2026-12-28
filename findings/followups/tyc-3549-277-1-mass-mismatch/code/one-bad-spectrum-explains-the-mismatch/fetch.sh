#!/bin/bash
# Gaia DR4 passes, speeds, spectra and catalogue row of TYC 3549-277-1
mkdir -p ea sp_tyc sp_leo; I=2133676466313603968
curl -s -o ea/$I.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$I"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$I"
python tap.py rvsorb.csv "SELECT * FROM gaiadr4.rvs_two_body_orbit WHERE source_id=$I"
python rv.py $I; python getsp.py
