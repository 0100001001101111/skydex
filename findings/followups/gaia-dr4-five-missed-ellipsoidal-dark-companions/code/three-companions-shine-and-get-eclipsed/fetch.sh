#!/bin/sh
# Downloads everything (about 20 MB, a few minutes). Python needs numpy, scipy, astropy, emcee, requests; the model needs gcc.
IDS="164926263130116736 5920216043594219904 5199054342693839872 5833310404020514432 6721476350561446784"
L=$(echo $IDS | tr ' ' ',')
python3 tap.py nss.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($L)"
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($L)"
mkdir -p ep sp t
python3 ep.py $IDS
python3 rv.py $IDS
python3 lcget.py 58287289 75845708 394826728 424268327 88608442
for i in $IDS; do curl -s -o sp/$i.EPOCH_SPECTRUM_RVS.csv "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$i&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"; done
