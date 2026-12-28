#!/bin/sh
# Downloads everything (a few MB). Python needs numpy, scipy, astropy, emcee, requests; the model needs gcc. The folder ctl/ holds the control stars.
cp ../../../../code/tyche-2026-gaia-dr4-tess-four-chromatic-ellipsoidal-giants/catalog.csv entry.csv
mkdir -p ep ctl/ep
get(){ L=$(echo $* | tr ' ' ','); python3 tap.py nss.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($L)"; python3 tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($L)"; python3 ep.py $*; }
get 6432964155820596864 6648454003772324608 5552683945342402048 6847434375394217216
cp tap.py ep.py quad.py orbit.py model.py model_np.py lcfit.py con.py cmp.py radius.py colour.py ctl/; cp fold_ctl.py ctl/fold.py
cd ctl; get 164926263130116736 5920216043594219904 5199054342693839872 5833310404020514432 6721476350561446784; cd ..; python3 ctl_setup.py
