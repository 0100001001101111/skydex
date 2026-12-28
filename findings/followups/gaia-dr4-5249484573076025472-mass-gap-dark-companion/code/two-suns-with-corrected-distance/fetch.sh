#!/bin/bash
# Downloads the data (about 15 MB). Python needs numpy, scipy, astropy, requests, duckdb, pandas.
I="5388401961667825408 5249484573076025472 394291917765911552 4317842949006530048 2768541352135906688 1921926469721826560 5274668959928784256 5887943560602692352"; mkdir -p ea nb t
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($(echo $I | tr ' ' ','))"; cp g4.csv g4all.csv
for i in $I; do curl -s -o ea/$i.csv "$D$i"; done
python3 rv.py $I; python3 nbq.py; python3 lcq.py 147346546
C="source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,parallax_error,tentative_parallax_bias,pmra,pmdec,radial_velocity,ruwe"
python3 tap.py lmc.csv "SELECT $C FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',80.9,-69.0,6)) AND phot_g_mean_mag BETWEEN 10.5 AND 14 AND radial_velocity BETWEEN 200 AND 350"
python3 tap.py smc.csv "SELECT $C FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',14,-72.7,3)) AND phot_g_mean_mag BETWEEN 10.5 AND 14 AND radial_velocity BETWEEN 100 AND 230"
python3 tap.py lmcf.csv "SELECT TOP 6000 $C FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',80.9,-69.0,3)) AND phot_g_mean_mag BETWEEN 17 AND 17.7 AND bp_rp BETWEEN 0.8 AND 1.6 AND pmra BETWEEN 1.4 AND 2.2 AND pmdec BETWEEN -0.3 AND 1.0 AND random_index<400000000"
