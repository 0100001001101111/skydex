#!/bin/bash
# run after fetch.sh. Needs numpy, pandas, astropy, requests, scipy
python3 ana.py > ana.txt; python3 col2.py > col2.txt; python3 quiet.py > quiet.txt; python3 colour.py > colour.txt
