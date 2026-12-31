#!/bin/bash
# Gaia DR4 rows, epoch data; ZTF; TESS cutouts; files of the entry; known planets
mkdir -p d zt entry tc
for f in candidates.csv dips.csv folded.csv; do curl -s "https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/planet-candidates-tic-224290890/$f" -o entry/$f; done
I="(1573497900666734848,850928202109081728,646950618854338688)"
python3 tap.py d/src.csv "SELECT source_id,ra,dec,parallax,phot_g_mean_mag,bp_rp,ruwe,radial_velocity,radial_velocity_error,rv_nb_transits,phot_g_n_obs FROM gaiadr4.gaia_source WHERE source_id IN $I"
for t in nss_two_body_orbit vari_eclipsing_binary vari_planetary_transit gaia_exoplanet_candidates; do python3 tap.py d/t_$t.csv "SELECT * FROM gaiadr4.$t WHERE source_id IN $I"; done
for s in 1573497900666734848 850928202109081728 646950618854338688; do for t in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE; do curl -s -G "https://gea.esac.esa.int/data-server/data" --data-urlencode FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode RETRIEVAL_TYPE=$t --data-urlencode "ID=Gaia DR4 $s" -o d/${s}_$t.csv; done; done
bash ztf.sh
cut(){ curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$2&dec=$3&y=15&x=15&sector=$4" -o tc/$1_$4.zip; unzip -p tc/$1_$4.zip > tc/$1_$4.fits; rm tc/$1_$4.zip; }
for s in 15 21 22 41 48 49 75 76; do cut A 183.33381 54.92181 $s; done; for s in 21 48 75; do cut B 161.47655 55.68218 $s; done; for s in 21 48; do cut C 147.86310 26.98444 $s; done
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o eem.txt
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "query=select pl_name,ra,dec,pl_orbper,pl_tranmid,pl_trandep,pl_trandur,pl_ratror,sy_gaiamag,st_teff,pl_imppar from pscomppars where dec>-20 and sy_gaiamag between 13.6 and 16.2 and pl_trandep>1.8 and pl_orbper<5 and tran_flag=1 order by pl_trandep desc" --data-urlencode format=csv > d/known.csv
bash known.sh
# neighbours
python3 tap.py d/near.csv "SELECT source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag,bp_rp FROM gaiadr3.gaia_source WHERE phot_g_mean_mag<20 AND (1=CONTAINS(POINT(ra,dec),CIRCLE(183.33381,54.92181,0.04)) OR 1=CONTAINS(POINT(ra,dec),CIRCLE(161.47656,55.68218,0.04)) OR 1=CONTAINS(POINT(ra,dec),CIRCLE(147.86312,26.98444,0.04)))"
