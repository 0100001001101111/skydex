#!/bin/bash
# seven TESS image cutouts (about 120 MB) and the entry's script and light curves
mkdir -p src tc x theirs; RAW=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/tic-21184647-5h
curl -s $RAW/make_light_curve.py -o src/make_light_curve.py
for s in 7 34 44 45 46 72 1751; do curl -sL -o tc/$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=128.754674&dec=12.485578&y=15&x=15&sector=$s"; done
python3 -c "
import zipfile,glob,re
for z in glob.glob('tc/*.zip'):
    Z=zipfile.ZipFile(z)
    for n in Z.namelist(): open('x/t_s%03d.fits'%int(re.search(r's(\d{4})',n)[1]),'wb').write(Z.read(n))"
