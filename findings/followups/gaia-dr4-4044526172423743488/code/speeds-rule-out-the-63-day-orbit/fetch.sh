#!/bin/bash
# Data: Gaia DR4 passes, speeds and tables for TYC 7401-2235-1, and the control stars
mkdir -p ea
I=4044526172423743488
curl -s -o ea/$I.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$I"
python rv.py $I
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$I"
C="FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS s ON s.source_id=n.source_id"
python tap.py sb.csv "SELECT TOP 40 n.source_id,n.solution_type,n.period,n.eccentricity,n.semi_amplitude_primary,s.phot_g_mean_mag,s.teff,s.vbroad $C WHERE s.teff BETWEEN 8300 AND 9800 AND s.phot_g_mean_mag BETWEEN 11 AND 12.3 AND n.semi_amplitude_primary BETWEEN 45 AND 90 AND n.period BETWEEN 10 AND 200"
python tap.py sky.csv "SELECT TOP 400 n.source_id,n.solution_type,n.period,n.eccentricity,n.semi_major_axis,n.inclination,n.parallax,n.significance,s.tentative_parallax_bias,s.phot_g_mean_mag,s.teff $C WHERE s.teff BETWEEN 7800 AND 10000 AND s.phot_g_mean_mag BETWEEN 10 AND 12.4 AND n.semi_major_axis>0 AND n.period BETWEEN 20 AND 600"
