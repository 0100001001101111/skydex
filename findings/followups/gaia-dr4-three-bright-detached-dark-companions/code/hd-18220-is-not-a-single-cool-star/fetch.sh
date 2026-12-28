#!/bin/bash
# Fetches everything the scripts need. Run in an empty folder with the scripts, names.csv, dw.csv and dwarfs1_nuv.csv in it.
S=5065286383666887680; mkdir -p sp xp
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
curl -s -o EA.csv "$D&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$S"; python3 rv.py $S
C="g.source_id,g.ra,g.dec,g.b,g.parallax,g.phot_g_mean_mag,g.bp_rp,g.ruwe,a.mh_gspspec,a.logg_gspspec,a.teff_gspspec,g.radial_velocity_error,g.pmra,g.pmdec"
F="from gaiadr3.gaia_source g left join gaiadr3.astrophysical_parameters a on a.source_id=g.source_id"
python3 tap.py targets.csv "select $C $F where g.source_id in ($(cut -d, -f1 names.csv | paste -sd,))"
python3 tap.py gi.csv "select top 3000 $C $F where g.phot_g_mean_mag between 6.3 and 8.6 and g.bp_rp between 1.2 and 1.5 and g.parallax between 1.8 and 6 and g.ruwe<1.3 and abs(g.b)>30 and g.radial_velocity_error<0.25 and g.non_single_star=0"
python3 tap.py g4.csv "select * from gaiadr4.gaia_source where source_id=$S"
python3 galex.py targets.csv; python3 galex.py gi.csv
# giants with measured pulsations, Hon et al. 2021
for r in 3..10 10..15 15..20 20..25 25..30 30..40 40..60 60..90; do
  curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/919/131&-out=TIC,numax,e_numax,Tmag,Teff,Rstar,Lstar,RUWE,_RA,_DE&numax=$r&Tmag=%3C8.6&-out.max=99999" | grep -E '^ *[0-9]' > hon_${r%%.*}.tsv; done
python3 pick.py; python3 extra.py                  # twins.txt, bright.txt, idsB.txt
python3 tap.py dr4b.csv "select source_id,ruwe,radial_velocity_origin,rv_renormalised_gof,vbroad from gaiadr4.gaia_source where source_id in ($(cat idsB.txt))"
for i in $S $(cat bright.txt; echo; cat twins.txt); do
  curl -s -o sp/$i.csv "$D&RETRIEVAL_TYPE=MEAN_SPECTRUM_RVS&ID=Gaia+DR4+$i"; curl -s -o xp/$i.csv "$D&RETRIEVAL_TYPE=MEAN_SPECTRUM_XP&ID=Gaia+DR4+$i"; done
for i in $(tail -n +2 dw.csv | cut -d, -f1); do curl -s -o xp/$i.csv "$D&RETRIEVAL_TYPE=MEAN_SPECTRUM_XP&ID=Gaia+DR4+$i"; done
