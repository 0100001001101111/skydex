#!/bin/bash
# run after fetch.sh. Needs numpy, scipy, pandas, astropy
python3 ew.py; python3 flux.py; python3 phot.py > phot.txt; python3 cmp.py > cmp.txt; python3 scaled.py > scaled.txt; python3 joint.py > joint.txt; python3 trend.py > trend.txt; python3 order.py > order.txt
