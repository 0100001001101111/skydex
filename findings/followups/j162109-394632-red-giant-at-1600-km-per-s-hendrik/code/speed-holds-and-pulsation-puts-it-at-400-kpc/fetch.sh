#!/bin/bash
# spectrum.csv and template.csv are the entry's files. neigh.csv: 30 neighbour stars (Gaia DR3, RP 18.45-18.95, BP-RP 1.6-2.8, within 0.35 deg)
# Gaia archive (ADQL): field.csv = gaiadr4.gaia_source within 3.5 deg, G 19.70-20.05; lmc.csv = gaiadr3.vari_long_period_variable joined with gaia_source,
# circle 80.9 -69.75, 5 deg, BP-RP 1.8-3.2; leo.csv = gaiadr4.gaia_source, circle 152.1171 12.3064, 0.15 deg, G 19.6-20.1, BP-RP > 1.2, parallax < 3 errors
# qso.csv = field.csv matched within 0.7 arcsec to the SDSS DR16 quasar list (VizieR VII/289)
mkdir -p d; z="https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?FORMAT=csv&BAD_CATFLAGS_MASK=32768"
curl -s "$z&POS=CIRCLE+245.29+39.775713+0.0006" -o d/ztf.csv
tail -n +2 neigh.csv | while IFS=, read i r e; do curl -s "$z&POS=CIRCLE+$r+$e+0.0005" -o d/z_$i.csv; done
curl -s -G https://gea.esac.esa.int/data-server/data --data-urlencode RETRIEVAL_TYPE=EPOCH_PHOTOMETRY --data-urlencode "ID=Gaia DR4 1380513883206452736" --data-urlencode "RELEASE=Gaia DR4" --data-urlencode DATA_STRUCTURE=DATAMODEL_STANDARD --data-urlencode FORMAT=csv -o d/EPOCH_PHOTOMETRY.csv
