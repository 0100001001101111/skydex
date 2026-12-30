#!/bin/sh
# 20 VLASS quick-look images (1 GB, from the Canadian archive) and the RACS catalogues around each source
set -e
mkdir -p im1 cat
python3 cadc.py
python3 dlf.py
python3 casda.py
