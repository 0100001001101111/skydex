#!/bin/bash
# Light curves of the two entries, Gaia DR4 visits, ASAS-SN, TESS cutouts (9x9 pixels)
R=https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code; mkdir -p d
g() { mkdir -p entry/$1; for f in lightcurve.csv reproduce.py; do curl -sL $R/$2/$f -o entry/$1/$f; done; cp entry/$1/lightcurve.csv entry/$1_lightcurve.csv; }
g 12857 ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik; g 20045 ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik
for s in 4658320090516766336 4657695018117070080; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/EPOCH_PHOTOMETRY_$s.csv; done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%204657695018117070080/lc?format=csv" -o d/asas_4657695018117070080.csv
for a in "12857 79.93009 -68.64687" "20045 83.91821 -69.02538"; do for s in 1 2 3 4 5 6 7 9 11 12 13 27 28 29 30 31 32 33 35 36 37 38 39 61 62 63 64 65 66 67 68 69 87 88 89 90 93 94 95 96 97 98; do echo $a $s; done; done | xargs -P 6 -L 1 bash -c 'curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$1&dec=$2&y=9&x=9&sector=$3" -o d/tc_$0_$3.zip; mkdir -p d/tc_$0_$3; python3 -m zipfile -e d/tc_$0_$3.zip d/tc_$0_$3'
