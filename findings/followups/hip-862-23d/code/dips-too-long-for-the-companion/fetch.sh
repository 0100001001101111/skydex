#!/bin/bash
# Official TESS light curves of both stars (2 minutes where they exist, else TESS-SPOC, else QLP); Gaia values; table of normal stars
mkdir -p d tc; [ -s d/list.txt ] || python3 list.py > d/list.txt
[ -s eem.txt ] || curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o eem.txt
python3 - <<'P' > d/get.txt
R=[l.split() for l in open('d/list.txt')]; best={}
for t,p,s,e,u in R:
    r={'SPOC':0,'TESS-SPOC':1,'QLP':2}[p]; k=(t,s)
    if k not in best or r<best[k][0]: best[k]=(r,p,u)
for (t,s),(r,p,u) in best.items(): print(u,'tc/%s_%s_s%04d.fits'%(t,p,int(s)))
P
xargs -P 5 -L 1 bash -c 'head -c 6 $1 2>/dev/null | grep -q SIMPLE || curl -sL -m 90 "https://mast.stsci.edu/api/v0.1/Download/file?uri=$0" -o $1' < d/get.txt
