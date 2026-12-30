#!/bin/sh
# catalogs of the 13 pages, ExoFOP and NASA archive tables, Gaia DR4 rows, and about 1900 light curves (1 GB)
set -e
mkdir -p cat arch lc sp k2
for b in 003 004-part-1 004-part-2 004-part-3 005-part-1 005-part-2 006-part-1 006-part-2 006-part-3 006-part-4 007-part-1 007-part-2 007-part-3; do
  curl -sf -o c_$b.csv "https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/validated-planets-batch-$b/catalog.csv"; cp c_$b.csv cat/validated-planets-batch-$b.csv; done
curl -s "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv" -o toi.csv
curl -s "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv" -o ctoi.csv
q(){ curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "query=$2" --data-urlencode format=csv -o arch/$1.csv; }
q koi "select kepid,kepoi_name,koi_disposition,koi_score,koi_period,koi_prad,koi_comment from q1_q17_dr25_koi"
q koic "select kepid,kepoi_name,koi_disposition,koi_score,koi_period,koi_prad,koi_comment from cumulative"
q k2 "select epic_hostname,epic_candname,pl_name,disposition,disp_refname,pl_orbper,pl_rade from k2pandc"
q toi "select toi,tid,tfopwg_disp,pl_orbper,pl_rade from toi"
q k2st "select epic_hostname,st_rad,st_mass,st_logg,st_teff,disp_refname from k2pandc"
python3 gq.py
python3 lst2.py
python3 dl2.py
python3 dlk.py
python3 n3w.py
python3 n4.py
