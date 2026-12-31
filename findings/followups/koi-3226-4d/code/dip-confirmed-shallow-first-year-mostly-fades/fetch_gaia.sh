#!/bin/bash
# Gaia DR4 speeds of each visit, and like stars from Gaia DR3
mkdir -p d
for s in 2076657232110609664 2101484312045064704; do curl -s -m 60 -G https://gea.esac.esa.int/data-server/data --data-urlencode "RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE" --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/EPOCH_PARAMETERS_RVS_SINGLE.$s; done
python3 -I tap.py d/twins.csv "SELECT TOP 3000 g.source_id,g.vbroad,g.vbroad_error,g.grvs_mag,g.teff_gspphot,g.rv_nb_transits,g.rv_renormalised_gof,g.rv_chisq_pvalue,g.radial_velocity_error,g.rv_amplitude_robust,g.ruwe FROM gaiadr3.gaia_source AS g WHERE g.vbroad BETWEEN 38 AND 54 AND g.grvs_mag BETWEEN 11.2 AND 11.8 AND g.teff_gspphot BETWEEN 6300 AND 7000 AND g.ruwe<1.2 AND g.rv_nb_transits>=15"
