#!/bin/bash
# run after fetch.sh, in this order. Needs numpy, scipy, astropy. About 2 minutes on 9 cores
python3 k2.py > k2.txt; python3 choose.py > choose.txt; python3 search.py > search.txt; python3 count.py > count.txt; python3 count2.py > count2.txt
