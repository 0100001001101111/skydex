#!/bin/bash
# K2 images, the K2SFF light curves and the cleaned light of the entry (MAST often answers with error 503: repeat)
mkdir -p tpf pub entry; M=https://archive.stsci.edu
curl -s -L -o tpf/c06.fits.gz "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:K2/url/missions/k2/target_pixel_files/c6/212600000/75000/ktwo212675239-c06_lpd-targ.fits.gz"
curl -s -L -o tpf/c17.fits.gz $M/missions/k2/target_pixel_files/c17/212600000/75000/ktwo212675239-c17_lpd-targ.fits.gz
for c in 06 17; do curl -s -L -o pub/sff$c.fits $M/hlsps/k2sff/c$c/212600000/75239/hlsp_k2sff_k2_lightcurve_212675239-c${c}_kepler_v1_llc.fits; curl -s -o entry/light_c$c.csv https://raw.githubusercontent.com/dexes-org/skydex/main/findings/code/tic-187310205-7h/light_c$c.csv; done
