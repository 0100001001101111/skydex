#!/bin/bash
# one TESS cutout of 17x17 pixels: getone.sh key ra dec sector
d=good/$1_$4; ls $d/*.fits >/dev/null 2>&1 && exit; mkdir -p $d; curl -sL -m 200 -o $d/c.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$2&dec=$3&y=17&x=17&units=px&sector=$4" && python3 -m zipfile -e $d/c.zip $d; rm -f $d/c.zip
