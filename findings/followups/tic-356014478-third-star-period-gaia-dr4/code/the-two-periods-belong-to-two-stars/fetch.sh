#!/bin/bash
# TESS light curves (TARS, QLP), TESS cutouts, Gaia DR4 single visits of both stars
mkdir -p d
curl -s 'https://mast.stsci.edu/api/v0/invoke' --data-urlencode 'request={"service":"Mast.Caom.Filtered","format":"json","params":{"columns":"provenance_name,sequence_number,dataURL","filters":[{"paramName":"target_name","values":["356014478"]},{"paramName":"dataproduct_type","values":["timeseries"]}]}}' | python3 -Ic "
import json,sys
for r in json.load(sys.stdin)['data']:
    if not r['dataURL'].endswith('dvt.fits'): print(r['provenance_name']+'_%02d.fits'%r['sequence_number'],r['dataURL'])" > urls.txt
xargs -a urls.txt -P 8 -L 1 bash -c 'curl -sL "https://mast.stsci.edu/api/v0.1/Download/file?uri=$1" -o d/$0'
for s in 15 17 21 24 40 47 51 54 56 58 60 74 76 79 82 85; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=254.309&dec=66.9556&y=11&x=11&sector=$s" -o d/tc_$s.zip; mkdir -p d/tc_$s; python3 -m zipfile -e d/tc_$s.zip d/tc_$s; done
for s in 1636535307469148544 1636535307469149056; do for r in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_ASTROMETRY; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=$r --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/${r}_$s.csv; done; done
