#!/bin/bash
# ZTF light curves of the three stars, g and r
mkdir -p zt; tail -n +2 d/src.csv | while IFS=, read s ra dec x; do for b in g r; do echo "$s $ra $dec $b"; done; done | xargs -P 3 -L1 bash -c '[ -s zt/$0_$3.csv ] || curl -s -m 110 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$1+$2+0.0005&BANDNAME=$3&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o zt/$0_$3.csv'; wc -l zt/*
