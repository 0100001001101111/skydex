#!/bin/bash
# Gaia DR4 brightness visits, ZTF, CoRoT (NASA Exoplanet Archive) and TESS cutouts of both stars
mkdir -p d; B=https://exoplanetarchive.ipac.caltech.edu/data/ETSS/corot_exo/lightcurve
for s in 3317763731089139584 3319100389334765056 3319100393631468416 3319100393631466624 3319100393628233600 3319100389334765184 3319100324911990272; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/ep_$s.csv; done
z() { curl -s -G "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves" --data-urlencode "POS=CIRCLE $1 $2 0.0006" -d FORMAT=csv -d BAD_CATFLAGS_MASK=32768 -o $3; }
z 93.39616 4.38733 d/ztfA.csv; z 92.30624918 6.47238982 d/ztfB.csv
curl -sL $B/LRa03/EN2_STAR_MON_0102382122_20091003T223149_20100301T055610_lc.tbl -o d/c_0102382122.tbl
curl -sL $B/LRa04/EN2_STAR_MON_0605095089_20100929T140053_20101216T035038_lc.tbl -o d/c_0605095089.tbl
for s in 6 33 87; do echo "92.30624918 6.47238982 B $s"; echo "93.39616 4.38733 A $s"; done | xargs -P 6 -L 1 bash -c 'curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$0&dec=$1&y=11&x=11&sector=$3" -o d/$2_$3.zip; python3 -m zipfile -e d/$2_$3.zip d/tc_$2_$3'
