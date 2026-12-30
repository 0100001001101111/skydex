#!/bin/bash
# names of all light curve files of three sectors, the first 60 kB of each file (2 GB in all, 4 minutes), and the raw pixels of TOI-4844
for s in 110 109 88; do python3 lst.py $s; python3 head.py $s; done
B=https://stpubdata.s3.amazonaws.com/tess/public/tid; mkdir -p tp
for x in s0061/tess2023018032328-s0061:0250 s0062/tess2023043185947-s0062:0254 s0088/tess2025014115807-s0088:0285 s0089/tess2025042113628-s0089:0286 s0110/tess2026304202459-s0110:0312; do
s=${x%%/*}; r=${x#*/}; for k in lc tp; do f=${r%%:*}-0000000143994382-${r##*:}-s_$k.fits; curl -s $B/$s/0000/0001/4399/4382/$f -o tp/$f; done; done
