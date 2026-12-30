#!/bin/bash
# TESS cutouts, 25x25 pixels: gettc.sh key ra dec sector...
k=$1; ra=$2; de=$3; shift 3
for s in "$@"; do ( mkdir -p tc/${k}_$s; curl -sL -m 110 -o tc/${k}_$s/c.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$ra&dec=$de&y=25&x=25&units=px&sector=$s"; python3 -m zipfile -e tc/${k}_$s/c.zip tc/${k}_$s; rm tc/${k}_$s/c.zip ) & done; wait
