#!/bin/bash
# SuperWASP DR1 (NASA Exoplanet Archive): the star and its neighbours of similar brightness; Gaia DR4 visits of the star
A=https://exoplanetarchive.ipac.caltech.edu; mkdir -p d wasp
curl -s -m 100 -G $A/TAP/sync --data-urlencode "query=select sourceid,ra,dec,wasp_mag,npts,tile,tm_medabsdev from superwasptimeseries where ra between 285.3 and 287.3 and dec between -43.0 and -41.45 and wasp_mag between 11.2 and 13.0 and npts>8000" --data-urlencode format=csv > d/stars.csv
wc -l d/stars.csv
get(){ o="wasp/$(echo "$1"|tr ' ' '_').fits"; [ -s "$o" ] || curl -s -m 100 "$A/data/ETSS/SuperWASP/FITS/DR1/$2/$(echo "$1"|sed 's/ /%20/g').fits" -o "$o"; }
export -f get; export A
tail -n +2 d/stars.csv | awk -F, '{gsub(/"/,"");print $1"|"$6}' | xargs -P 8 -d '\n' -I{} bash -c 'IFS="|" read a b <<< "{}"; get "$a" "$b"'
curl -s -m 60 -G "https://gea.esac.esa.int/data-server/data" --data-urlencode FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 6712580025863902720" -o d/EPOCH_PHOTOMETRY
# files of the entry
mkdir -p entry as kn; for f in periods.csv hatpi_night_2023.csv tess_dip_2020.csv; do curl -s "https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-61024636-second-transit/$f" -o entry/$f; done
# ASAS-SN: comparison stars from Gaia DR3, then the light curves one by one; known planets
python3 tap.py d/cmp.csv "SELECT source_id,phot_g_mean_mag,bp_rp FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(286.294796,-42.222359,1.2)) AND phot_g_mean_mag BETWEEN 11.6 AND 12.0 AND bp_rp BETWEEN 0.7 AND 1.5"
python3 asget.py; python3 known.py > known.txt
