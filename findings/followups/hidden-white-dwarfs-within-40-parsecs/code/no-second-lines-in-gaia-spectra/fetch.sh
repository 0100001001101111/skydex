#!/bin/sh
# tables of the entry, Gaia orbits, single Gaia spectra and speeds, colours of nearby stars
set -e
mkdir -p src ep
U=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/hidden-white-dwarfs-within-40-parsecs
for f in systems companions main_sequence; do curl -s -o src/$f.csv $U/$f.csv; done
python3 pick.py   # gs.csv, nss.csv
python3 dls.py    # ep/ and tmp.csv
Q="SELECT source_id,parallax,phot_g_mean_mag AS g,bp_rp,grvs_mag,ruwe FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<13.5 AND parallax BETWEEN"
python3 tap.py near_a.csv "$Q 50 AND 60"
python3 tap.py near_c.csv "$Q 80 AND 800"   # the slice 60 to 80 was refused by the archive on 30 Dec 2026 and is not used
(cat near_a.csv; tail -n +2 near_c.csv) > near.csv
I=$(ls ep | sed 's/.*\.//' | sort -u | paste -sd, -)
python3 tap.py grvs.csv "SELECT source_id,parallax,phot_g_mean_mag AS g,bp_rp,grvs_mag FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
