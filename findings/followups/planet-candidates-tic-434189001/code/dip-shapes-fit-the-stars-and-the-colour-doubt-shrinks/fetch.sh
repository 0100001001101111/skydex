#!/bin/bash
# six TESS cutouts (300 MB), ZTF light curves of the stars and their neighbours (15 MB), light curve of the entry
mkdir -p src tc; curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/planet-candidates-tic-434189001/lightcurves.csv -o src/lightcurves.csv
while read n r d; do
 for s in 56 83; do curl -sL -o tc/${n}_$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$r&dec=$d&y=15&x=15&sector=$s"; done
 for b in g r i; do curl -s -o ztf_${n}_$b.csv "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20$r%20$d%200.09&BANDNAME=$b&MAG=13.0%2015.8&NOBS_MIN=60&BAD_CATFLAGS_MASK=32768&FORMAT=csv"; done
done < stars.txt
