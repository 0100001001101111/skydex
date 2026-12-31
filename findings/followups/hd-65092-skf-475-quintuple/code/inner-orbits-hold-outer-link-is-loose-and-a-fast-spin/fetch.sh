#!/bin/bash
# Gaia DR4 speeds and positions of C and A, catalogue rows, bright-star sample, TESS cutouts
mkdir -p gp tc
g(){ curl -s -G https://gea.esac.esa.int/data-server/data -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $2" -o gp/$3; }
g EPOCH_PARAMETERS_RVS_SINGLE 5531530956541404672 rv.csv; g EPOCH_ASTROMETRY 5531530956541404672 ast.csv; g EPOCH_PARAMETERS_RVS_SINGLE 5531530887821946752 rvA.csv
python3 tap.py envB.csv "SELECT * FROM gaiadr4.gaia_source_environment WHERE ra BETWEEN 118.783 AND 118.800 AND dec BETWEEN -43.880 AND -43.860"
python3 tap.py group.csv "SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag AS g,bp_rp,ruwe,radial_velocity AS rv FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(118.796,-43.876,5)) AND parallax BETWEEN 5.3 AND 6.9 AND phot_g_mean_mag<17.5 AND parallax_over_error>20"
python3 brq.py
for s in 7 8 34 35 61 62 88 89; do curl -s -L "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=118.7912&dec=-43.8691&y=13&x=13&sector=$s" -o tc/s$s.zip; done
