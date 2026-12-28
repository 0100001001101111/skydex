#!/bin/bash
# ZTF light curves of the stars in tic.csv
mkdir -p z; while IFS=, read s tic k te ra dec g; do [ "$s" = source_id ] && continue; f=z/${s:0:4}.csv; [ $(wc -l < $f 2>/dev/null || echo 0) -gt 50 ] || curl -s -m 100 -o $f "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$ra+$dec+0.0005&BAD_CATFLAGS_MASK=32768&FORMAT=csv"; done < tic.csv
