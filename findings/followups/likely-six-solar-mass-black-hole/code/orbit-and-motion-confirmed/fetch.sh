#!/bin/bash
# Fetches the data. Run in an empty folder with the scripts, templates.txt, tp.txt and tl_used.csv in it.
S=4306843262838331008; mkdir -p tp; cp tl_used.csv tl.csv
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
curl -s -o EA.csv "$D&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$S"
curl -s -o SP.zip "$D&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&ID=Gaia+DR4+$S"
python3 rv.py $S      # visit times
for i in $(cat templates.txt); do curl -s -o tp/$i.csv "$D&RETRIEVAL_TYPE=MEAN_SPECTRUM_RVS&ID=Gaia+DR4+$i"; done
# then, in this order: wob.py mass.py orb.py run.py joint2.py falarm.py pair.py
