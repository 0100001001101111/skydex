#!/bin/bash
# Gaia DR4 epoch data of the star and 120 neighbours, Pan-STARRS DR2 detections, ZTF light curves from IRSA (slow: about 2 minutes per file)
python3 tap.py nb.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,phot_g_n_obs,phot_variable_flag,DISTANCE(POINT(ra,dec),POINT(302.744250,21.433587))*3600 AS sep FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(302.744250,21.433587,0.12)) AND phot_g_mean_mag BETWEEN 17.7 AND 18.9"
python3 getep.py
curl -s -G https://gea.esac.esa.int/data-server/data -d FORMAT=csv -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY --data-urlencode "RELEASE=Gaia DR4" --data-urlencode "ID=Gaia DR4 1829649475346614400" -o ast.csv
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=302.744250&dec=21.433587&radius=0.04&pagesize=200000&columns=%5BobjID,filterID,imageID,obsTime,ra,dec,psfFlux,psfFluxErr,psfQfPerfect,psfMajorFWHM,infoFlag%5D" -o ps1nb.csv
Z="https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves"
curl -s -L "$Z?POS=CIRCLE+302.744250+21.433587+0.0005&FORMAT=csv" -o ztf.csv
curl -s -L "$Z?POS=CIRCLE+302.75675+21.433587+0.013&BANDNAME=g&NOBS_MIN=200&BAD_CATFLAGS_MASK=32768&FORMAT=csv" -o znb_g_0.csv
curl -s -L "$Z?POS=CIRCLE+302.73175+21.433587+0.013&BANDNAME=g&NOBS_MIN=200&BAD_CATFLAGS_MASK=32768&FORMAT=csv" -o znb_g_1.csv
curl -s https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/wdj2010p2126-sudden-drops/ztf_nights.csv -o entry_ztf_nights.csv
