#!/bin/bash
# gaia_visits.csv is the entry's table. Ground speeds: CORALIE (Barbato+ 2023), SOPHIE (Kiefer+ 2019), HIRES (Butler+ 2017), California Legacy Survey (Rosenthal+ 2021). HGCA: Brandt 2021
mkdir -p d; V=https://vizier.idia.ac.za/viz-bin/asu-tsv
get(){ curl -s "$V?-source=$1&$2&-out.max=9999&-out.all=1" -o d/$3; }
get J/A%2BA/674/A114/rvdata "x=1" cor.tsv; get J/A%2BA/631/A125 "Name=HD87899" s_87899.tsv; get J/AJ/153/208/table1 "Name=HD103459" h1.tsv; get J/ApJS/255/8/table6 "CPS=65430" cls_65430.tsv
while read n g p; do
  curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE --data-urlencode "ID=Gaia DR4 $g" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/rv_$n.csv
  curl -s "$V?-source=J/ApJS/254/42&-c=$p&-c.rs=8&-out.all=1" | grep -v "^#" | grep -v '^$' > d/hgca_$n.tsv
done <<'S'
HD87899 810438136660206592 152.30786%2B46.28386
HD154697 4367462362525377664 256.81056-2.86734
HD103459 3602296587073060224 178.71708-1.45286
HIP39064 670853314448533888 119.89225%2B20.84140
HD225155 2333073415404139264 0.97280-28.39388
HD11131 2461045711199481472 27.34656-10.70395
HD17155 4753355209745022208 40.89304-46.45721
S
