#!/bin/bash
# Gaia DR4 spectra and speeds; TESS 2-minute light (S42) and image cutouts; star table of E. Mamajek
I=72113570347479424; mkdir -p gp tc
g() { curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=$1 --data-urlencode "ID=Gaia DR4 $I" -o $2; }
g EPOCH_PARAMETERS_RVS_SINGLE gp/rv.csv; g EPOCH_SPECTRUM_RVS gp/sp.bin
curl -s https://stpubdata.s3.amazonaws.com/tess/public/tid/s0042/0000/0003/3713/4552/tess2021232031932-s0042-0000000337134552-0213-s_lc.fits -o tc/s42.fits
for s in 43 70 71; do curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=34.06707&dec=10.21801&y=11&x=11&sector=$s" -o tc/c$s.zip; done
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o eem.txt
