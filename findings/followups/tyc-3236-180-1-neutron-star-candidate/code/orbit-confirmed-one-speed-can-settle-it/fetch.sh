#!/bin/bash
# Downloads the data (about 60 MB). Python needs numpy, scipy, astropy, requests, duckdb, pandas.
I="394291917765911552 4317842949006530048 2768541352135906688 1921926469721826560 5274668959928784256 5887943560602692352"; mkdir -p ea nb t
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($(echo $I | tr ' ' ','))"
for i in $I; do curl -s -o ea/$i.csv "$D$i"; done
python3 rv.py $I; python3 ktic.py; sed -i 's/\r//' tic.csv
python3 nbq.py                                  # quiet neighbour stars (run again if some fail)
for k in t3236 t8923; do python3 rv.py $(ls nb/${k}_* | head -9 | sed 's/.*_//;s/.csv//'); done
for i in 306579232 352644993 202327142 131160986; do python3 lcq.py $i; done   # MAST is slow at times: repeat
