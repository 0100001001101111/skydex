#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy. Less than a minute
for s in k2 search tess shape star; do python3 $s.py > $s.txt; done
