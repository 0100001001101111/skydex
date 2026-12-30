#!/bin/bash
# table and Gaia light curves of the entry, Gaia rows, field giants (four queries of one minute), ultraviolet catalogues (VizieR mirror, slow)
mkdir -p src; for f in catalog.csv gaia_ep_four_targets.csv; do curl -s https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/gaia-dr4-four-eclipse-free-ellipsoidal-dark-companions/$f -o src/$f; done
python3 tap.py g.csv "select * from gaiadr4.gaia_source where source_id in (2009208966914852096,447047241583012736,5964684210833080064,5337911631850156032)"
while read s r d R; do python3 tap.py gf_$s.csv "select g.source_id,g.ra,g.dec,g.parallax,g.parallax_error,g.phot_g_mean_mag as g,g.phot_bp_mean_mag as bp,g.phot_rp_mean_mag as rp,g.ruwe,t.j_m,t.h_m,t.ks_m,t.ks_msigcom from gaiadr3.gaia_source as g join gaiadr3.tmass_psc_xsc_best_neighbour as x on g.source_id=x.source_id join gaiadr1.tmass_original_valid as t on x.original_ext_source_id=t.designation where 1=contains(point(g.ra,g.dec),circle($r,$d,$R)) and g.phot_g_mean_mag<15.6 and g.bp_rp>1.2"; done <<L
A 349.282518 56.467514 0.35
B 47.374561 53.750379 0.5
C 254.328228 -43.507793 0.5
D 165.24717 -61.602062 0.5
L
python3 viz.py igB,smC,smD 1080; python3 viz.py igA 500
