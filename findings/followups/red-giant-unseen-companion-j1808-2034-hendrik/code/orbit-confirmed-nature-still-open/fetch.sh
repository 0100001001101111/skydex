#!/bin/sh
# Gaia DR4 visit data of the star, OGLE list, control giants (Gaia and ZTF), infrared images, SkyMapper colours
set -e
mkdir -p ep gp zt im
python3 dl.py
python3 tap.py src.csv "select * from gaiadr4.gaia_source where source_id=4094164247651404928"
for f in ident.dat ell.dat; do curl -s https://www.astrouw.edu.pl/ogle/ogle4/OCVS/blg/ecl/$f -o ogle_$f; done
python3 ctl.py
python3 ids.py
python3 gp.py   # slow archive: we stopped at 203 of 300
python3 zt.py
h(){ curl -s "https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=$1&ra=272.0762098&dec=-20.5800989&fov=0.0084&width=150&height=150&projection=TAN&format=fits" -o im/$2.fits; }
for b in J H K; do h CDS/P/2MASS/$b 2$b; done
for b in Z Y J; do h CDS/P/VISTA/VVV/DR4/$b v$b; done
h CDS/P/VISTA/VVV/DR4/H/Bulge vH
for o in "272.07621-20.5801" "272.07621-20.2" "272.07621-20.95" "271.7-20.5801"; do curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/379/smssdr4&-c=$o&-c.rm=14&-out.max=99999&-out=RAICRS,DEICRS,flags,gPSF,e_gPSF,rPSF,e_rPSF,iPSF,e_iPSF,zPSF,e_zPSF,Gaia3Id1,Nself-15&rPSF=12..16.8&iPSF=%3C15.5" -o "sm_$o.tsv"; done
