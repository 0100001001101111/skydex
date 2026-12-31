#!/bin/bash
# Kepler long-cadence light curves of both stars (MAST), and the entries' tables
mkdir -p lc entry
for k in 006198256 005544450; do U=https://archive.stsci.edu/missions/kepler/lightcurves/${k:0:4}/$k; curl -s $U/ | grep -oE "kplr${k}-[0-9]+_llc.fits" | sort -u | sed "s|^|$U/|"; done | xargs -P 6 -I{} sh -c 'f=lc/$(basename {}); for i in 1 2 3; do [ "$(head -c 6 $f 2>/dev/null)" = SIMPLE ] || curl -s -m 60 {} -o $f; done'
ls lc | cut -c1-13 | sort | uniq -c
# all KOI and Kepler eclipsing binaries, to look for another star with the same clock
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "query=select kepid,kepoi_name,koi_period,koi_time0bk,koi_depth,koi_disposition,ra,dec from cumulative" --data-urlencode format=csv -o d/koi.csv
curl -s -m 90 "https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/AJ/151/68&-out.max=unlimited&-out=KIC,Per,BJD0,_RAJ2000,_DEJ2000" -o d/eb.tsv
