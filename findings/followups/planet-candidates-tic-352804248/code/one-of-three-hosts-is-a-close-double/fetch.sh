#!/bin/bash
# Gaia DR4 (positions, brightness, speeds of single visits), TESS cutouts, ZTF, ASAS-SN, sharp-image doubles; entry files go to entry/
mkdir -p d entry; for f in candidates.csv lightcurves.csv; do curl -sL https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/planet-candidates-tic-352804248/$f -o entry/$f; done
for s in 2697940095608824832 2665201037380345472 2844956860511468672; do for r in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_ASTROMETRY; do curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=$r --data-urlencode "ID=Gaia DR4 $s" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/${r}_$s.csv; done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20$s/lc?format=csv" -o d/asas_$s.csv; sleep 3; done
while read T ra dec S; do for s in $S; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$ra&dec=$dec&y=11&x=11&sector=$s" -o d/tc.zip; mkdir -p d/tc_${T}_$s; python3 -m zipfile -e d/tc.zip d/tc_${T}_$s; done
for b in g r; do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20$ra%20$dec%200.0006&BANDNAME=$b&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" -o d/ztf_${b}_$T.csv; done; done <<X
352804248 322.844991 3.106049 55 82
423270845 348.330223 7.146894 42 56 70 83 92
91027771 348.891964 27.199188 56 83
X
python3 -I tap.py d/nb_423270845.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,ipd_gof_harmonic_amplitude,ipd_gof_harmonic_phase,ipd_frac_high_gof,ipd_frac_multi_peak,astrometric_excess_noise,parallax,rv_nb_transits FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',348.330246,7.146866,1.2)) AND phot_g_mean_mag BETWEEN 13.9 AND 14.4"
python3 getnb.py    # single passes of the comparison stars, slow
curl -s "https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/AJ/153/71/table8&-out.max=9999&-out.all" > d/f8.tsv
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "query=select kepid,kepoi_name,ra,dec,koi_kepmag from cumulative" -d format=csv -o d/koi.csv
python3 koi1.py
