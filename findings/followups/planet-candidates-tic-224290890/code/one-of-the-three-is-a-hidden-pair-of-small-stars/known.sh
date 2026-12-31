#!/bin/bash
# ZTF light of eight real planets of similar brightness and depth (table from the NASA Exoplanet Archive in d/known.csv)
mkdir -p zk; grep -E "TOI-5293|TOI-3714|TOI-3757|Wendelstein-1 |TOI-7394|TOI-6034|Qatar-9|Wendelstein-2" d/known.csv | tr -d '"' | awk -F, '{gsub(/ /,"_",$1); for(i=0;i<2;i++) print $1,$2,$3,(i?"r":"g")}' | xargs -P 4 -L1 bash -c '[ -s zk/$0_$3.csv ] || curl -s -m 110 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$1+$2+0.0005&BANDNAME=$3&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o zk/$0_$3.csv'; wc -l zk/*
