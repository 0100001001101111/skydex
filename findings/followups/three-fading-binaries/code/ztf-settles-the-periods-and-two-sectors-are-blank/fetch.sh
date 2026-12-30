#!/bin/sh
# the entry's light curves, Gaia and ZTF data, ZTF exposure lists, TESS image cutouts (0.7 GB)
set -e
mkdir -p src ep
B=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/three-fading-binaries
for f in 1854_s15 1854_s55 1854_s56 1854_s82 5185_s109 5185_s31 5185_s4 9893_s20 9893_s47 9893_s60 catalog gaia ztf; do curl -sf -o src/$f.csv $B/$f.csv; done
python3 gz.py
for a in "9893 112.0802469 56.9201268" "5185 42.1734161 -4.5180816" "1854 318.2144071 32.6326259"; do set -- $a
  curl -sf -o ep/m_$1.csv "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS=$2,$3&ct=csv&COLUMNS=obsjd,filtercode,field,ccdid,qid,maglimit,seeing,infobits,exptime,filefracday"
done
bash gettc.sh 9893 112.0802469 56.9201268 20 47 60
bash gettc.sh 5185 42.1734161 -4.5180816 4 31 109
bash gettc.sh 1854 318.2144071 32.6326259 15 55 56 82
