#!/bin/bash
# image cutouts of the target and five comparison stars (about 1.4 GB) and two small files of the entry
mkdir -p src tc; RAW=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/tic-281704058-21d
for f in dips.csv model.csv; do curl -s $RAW/$f -o src/$f; done
python3 comp.py; python3 jobs.py > jobs.txt
for s in 1 2 28 29 68 69 95 96 103 104 105; do echo T 10.721773 -56.898727 $s 15; done > all.txt; sed 's/$/ 11/' jobs.txt >> all.txt
xargs -P 6 -L1 bash -c 'curl -sL -m 280 --retry 2 -o tc/$0_$3.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$1&dec=$2&y=$4&x=$4&sector=$3"' < all.txt
