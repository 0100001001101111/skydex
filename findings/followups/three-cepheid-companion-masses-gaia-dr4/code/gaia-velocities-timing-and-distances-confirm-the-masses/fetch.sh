#!/bin/bash
# Gaia DR4 and DR3 (ESA) and Mamajek's table of normal dwarfs. Published orbits (VizieR J/A+A/690/A284) are typed into stars.py.
mkdir -p d; I="5241780677399802624,5337191279937200256,5884729035255064064"
for s in ${I//,/ }; do for T in EPOCH_ASTROMETRY EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE; do curl -sL -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 $s" -d RETRIEVAL_TYPE=$T -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -o d/${T}_$s.csv; done; done
python3 tap.py d/cep3.csv "SELECT source_id,pf,p1_o,int_average_g,int_average_bp,int_average_rp FROM gaiadr3.vari_cepheid WHERE source_id IN ($I)"
python3 tap.py d/mass.csv "SELECT * FROM gaiadr4.nss_masses WHERE source_id IN ($I)"
python3 tap.py d/lmc.csv "SELECT c.source_id,c.pf,c.int_average_g,c.int_average_bp,c.int_average_rp FROM gaiadr3.vari_cepheid AS c JOIN gaiadr3.gaia_source AS g ON c.source_id=g.source_id WHERE c.pf BETWEEN 5 AND 25 AND c.type_best_classification='DCEP' AND g.ra BETWEEN 65 AND 95 AND g.dec BETWEEN -76 AND -62 AND g.phot_g_mean_mag>12.3 AND g.parallax<0.2"
curl -sL https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o mamajek.txt
