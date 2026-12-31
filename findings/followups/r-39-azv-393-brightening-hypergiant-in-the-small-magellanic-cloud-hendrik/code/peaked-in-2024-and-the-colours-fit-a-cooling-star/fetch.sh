#!/bin/bash
# R 39 = Gaia DR4 4687488965713758336. comp.csv: ten steady stars (Gaia DR3); refs.txt: comparison supergiants; neowise.csv: table of the entry
mkdir -p d/sp; s=4687488965713758336
for r in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_SPECTRUM_RVS; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=$r --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/$r.csv; done
python3 -m zipfile -e d/EPOCH_SPECTRUM_RVS.csv d/sp
a="https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20"
curl -s "$a$s/lc?format=csv" -o d/asas.csv; sleep 3
for c in $(tail -n +2 comp.csv | cut -d, -f1 | head -10); do curl -s "$a$c/lc?format=csv" -o d/c_$c.csv; sleep 3; done
q(){ curl -s -G https://archive.eso.org/tap_obs/sync --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode "QUERY=$1" -o $2; }
q "SELECT target_name,t_min,snr,dp_id,s_ra,s_dec FROM ivoa.ObsCore WHERE obs_collection='XShootU' AND s_dec<-70 AND s_ra<30" d/xs.csv
q "SELECT target_name,instrument_name,obs_collection,t_min,em_min,em_max,snr,proposal_id,dp_id,s_ra,s_dec FROM ivoa.ObsCore WHERE INTERSECTS(s_region,CIRCLE('ICRS',16.48467,-72.32911,0.02))=1 AND dataproduct_type='spectrum' AND instrument_name='GIRAFFE'" d/gir.csv
f="https://dataportal.eso.org/dataPortal/file"; curl -sL "$f/ADP.2024-10-24T11:58:09.675" -o d/x_shootu.fits
while read n t x; do curl -sL "$f/$(awk -F, -v n="$n" '$1==n{print $4}' d/xs.csv | head -1)" -o d/ref_$n.fits; done < refs.txt
