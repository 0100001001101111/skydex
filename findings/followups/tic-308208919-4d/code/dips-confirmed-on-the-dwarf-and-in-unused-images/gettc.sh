#!/bin/bash
# TESS image cutouts, 31x31 pixels, one call per sector
mkdir -p tc
for s in 2 29 69 96 106 107; do
 ( mkdir -p tc/s$s; curl -sL -m 300 -o tc/s$s/c.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=7.542088&dec=-34.449942&y=31&x=31&units=px&sector=$s"
   python3 -m zipfile -e tc/s$s/c.zip tc/s$s ) &
done; wait; ls -la tc/s*/
