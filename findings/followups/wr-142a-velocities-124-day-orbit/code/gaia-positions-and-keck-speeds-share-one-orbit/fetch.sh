#!/bin/bash
# Gaia DR4 passes, brightness, speeds and spectra (ESA); ZTF (IRSA); Keck speeds from the entry
I=2068434332539101056; mkdir -p d/sp entry
for T in EPOCH_ASTROMETRY EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_SPECTRUM_RVS; do curl -sL -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$T -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/${T}_$I.csv; done
python3 -m zipfile -e d/EPOCH_SPECTRUM_RVS_$I.csv d/sp
for b in g r i; do curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20306.0258%2041.4261%200.0005&BANDNAME=$b&FORMAT=csv" -o d/ztf_$b.csv; done
(head -1 d/ztf_g.csv; tail -qn +2 d/ztf_?.csv) > d/ztf.csv
curl -sL https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/wr-142a-velocities-124-day-orbit/wr142a-nightly-velocities.csv -o entry/wr142a-nightly-velocities.csv
