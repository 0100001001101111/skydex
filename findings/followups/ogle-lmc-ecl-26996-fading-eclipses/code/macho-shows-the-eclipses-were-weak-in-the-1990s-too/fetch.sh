#!/bin/bash
# OGLE-III/IV light, OGLE-III star map, MACHO light (NCI Australia), Gaia DR4 visits, TESS cutouts (9x9 pixels) for both stars and the control star 01431
mkdir -p d; cd d; O=https://www.astrouw.edu.pl/ogle
for b in I V; do curl -s $O/ogle3/OIII-CVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-01166.dat -o o3_${b}_01166.dat; for s in 01166 26996; do curl -s $O/ogle4/OCVS/lmc/ecl/phot/$b/OGLE-LMC-ECL-$s.dat -o o4_${b}_$s.dat; done; done
for s in 01431 01484; do curl -s $O/ogle4/OCVS/lmc/ecl/phot/I/OGLE-LMC-ECL-$s.dat -o o4_I_$s.dat; done
for f in ident ecl; do curl -s $O/ogle4/OCVS/lmc/ecl/$f.dat -o $f.dat; done
curl -s $O/ogle3/maps/lmc/maps/lmc134.7.map.bz2 -o lmc134.7.map.bz2
curl -sL https://macho.nci.org.au/macho_stars/DumpStar_45.txt.gz -o ds45.gz
curl -sL https://macho.nci.org.au/macho_photometry/F_45/F_45.1635.gz -o F_45.1635.gz
zcat F_45.1635.gz | awk -F';' '$4==974||$4==978||$4==995||$4==1438||$4==2241||$4==1092' > macho_26996.txt
for s in 4655422804281690368 4655534920110599296; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o EP_$s.csv; done
for a in "01166 72.333292 -69.268028" "26996 72.652083 -68.808667" "01431 72.636292 -68.820639"; do for s in {1..13} {27..39} {61..69} 87 88 89 90 93 94 95 96 97 98; do echo $a $s; done; done | xargs -P 6 -L 1 bash -c 'curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$1&dec=$2&y=9&x=9&sector=$3" -o tc_$0_$3.zip; mkdir -p tc_$0_$3; python3 -m zipfile -e tc_$0_$3.zip tc_$0_$3'
