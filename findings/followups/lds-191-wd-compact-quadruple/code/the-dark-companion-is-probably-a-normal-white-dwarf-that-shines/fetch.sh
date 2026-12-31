#!/bin/bash
# Gaia DR4 passes, Montreal white dwarf tables, comparison stars from Gaia, classes from Vincent et al. (2024)
I=5599365360779915008; mkdir -p gp mod
curl -s -G "https://gea.esac.esa.int/data-server/data" -d FORMAT=csv --data-urlencode "RELEASE=Gaia DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY --data-urlencode "ID=Gaia DR4 $I" -o gp/ast.csv
curl -s https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/AllTables.tar.gz | tar xz -C mod
C="g.source_id,g.parallax,g.parallax_error,g.phot_g_mean_mag as g3,g.phot_bp_mean_mag as bp,g.phot_rp_mean_mag as rp,g.ruwe,s.u_sdss_mag,s.g_sdss_mag,s.r_sdss_mag,s.i_sdss_mag,s.z_sdss_mag,s.u_sdss_flux_error/s.u_sdss_flux as eu,s.g_sdss_flux_error/s.g_sdss_flux as eg,s.r_sdss_flux_error/s.r_sdss_flux as er,s.i_sdss_flux_error/s.i_sdss_flux as ei,s.z_sdss_flux_error/s.z_sdss_flux as ez from gaiadr3.gaia_source as g join gaiadr3.synthetic_photometry_gspc as s on s.source_id=g.source_id"
python3 tap.py ctl.csv "select $C where g.parallax>9.5 and g.parallax_over_error>100 and g.bp_rp between -0.35 and 0.1 and g.phot_g_mean_mag+5*log10(g.parallax/100)>9.8 and g.ruwe<1.15"
python3 tap.py tgt.csv "select $C where g.source_id=$I"; tail -1 tgt.csv >> ctl.csv
python3 tap.py low.csv "select $C where g.parallax>6.5 and g.parallax_over_error>60 and g.bp_rp between -0.27 and -0.05 and g.phot_g_mean_mag+5*log10(g.parallax/100)>9.7 and g.phot_g_mean_mag+5*log10(g.parallax/100)<10.6+3*(g.bp_rp+0.17)"
: > vin.tsv; for t in 12000 13500 15000 16500 18000 19500 21000 22500 24000; do curl -s -G "https://vizier.idia.ac.za/viz-bin/asu-tsv" -d "-source=J/A+A/682/A5/catalog" -d "-out=GaiaDR3,SpType,PDA,PDB,Teff,logg,M" --data-urlencode "Teff=$t..$((t+1500))" -d "-out.max=20000" | grep "^[0-9]" >> vin.tsv; done
