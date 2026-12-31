#!/bin/bash
# Gaia DR4 (ESA): star list, single passes. MAST: Pan-STARRS DR2 single detections. IRSA: ZTF single-exposure positions.
mkdir -p d/zr; I=1818127211943458048
python3 tap.py d/src4.csv "SELECT * FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',309.844479,21.918878,0.05)) AND phot_g_mean_mag<20.7"
i=0; for c in "309.35,21.9" "310.35,21.9" "309.6,22.4" "310.1,22.4" "309.6,21.4" "310.1,21.4"; do i=$((i+1)); python3 tap.py d/tile_$i.csv "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',$c,0.22)) AND phot_g_mean_mag<20.9"; done
for s in $I $(cat nb.txt); do curl -sL -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $s" -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/EPOCH_ASTROMETRY_$s.csv; done
p="https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?radius=0.03&pagesize=100000&columns=%5BobjID,filterID,obsTime,ra,dec,psfFlux,psfQfPerfect,imageID%5D"
curl -s "$p&ra=309.844479&dec=21.918878" -o d/ps1_detection.csv
while read s r e x; do curl -s "$p&ra=$r&dec=$e" -o d/pp_$s.csv; done < pairlist.txt
z="https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?FORMAT=csv"
curl -s "$z&BANDNAME=g&POS=CIRCLE%20309.844479%2021.918878%200.033" -o d/zf_g.csv
# r band: the large request timed out, so one small request per star (zlist.txt)
while read s r e; do curl -s "$z&BANDNAME=r&POS=CIRCLE%20$r%20$e%200.0005" -o d/zr/$s.csv; done < zlist.txt
awk 'FNR>1||NR==1' d/zr/*.csv > d/zf_r.csv
