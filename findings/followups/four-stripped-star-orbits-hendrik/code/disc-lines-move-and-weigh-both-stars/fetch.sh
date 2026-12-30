#!/bin/sh
# single-visit spectra, speeds and photometry of the four stars from the Gaia DR4 archive, and the velocities of the entry
set -e
mkdir -p ep
python3 dl.py
curl -sf -o e_velocities.csv https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/four-stripped-star-orbits-hendrik/velocities.csv
