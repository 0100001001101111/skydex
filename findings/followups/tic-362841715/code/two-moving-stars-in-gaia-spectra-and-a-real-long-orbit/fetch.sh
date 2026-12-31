#!/bin/bash
# Gaia DR4 passes, brightness, velocities and spectra (ESA), TESS cutouts (MAST), the entry's events.csv
I=5946634872788140416; mkdir -p d entry d/sp_$I; g="https://gea.esac.esa.int/data-server/data"
for T in EPOCH_ASTROMETRY EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE EPOCH_SPECTRUM_RVS; do curl -sL -G $g --data-urlencode "ID=Gaia DR4 $I" -d RETRIEVAL_TYPE=$T -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/${T}_$I.csv; done
mv d/EPOCH_SPECTRUM_RVS_$I.csv d/spec.zip; python3 -m zipfile -e d/spec.zip d/sp_$I
for s in 39 66 93 103 104; do mkdir -p d/s$s; curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=266.181284&dec=-49.771598&y=11&x=11&sector=$s" -o d/s$s/c.zip; python3 -m zipfile -e d/s$s/c.zip d/s$s; done
curl -sL https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-362841715/events.csv -o entry/events.csv
