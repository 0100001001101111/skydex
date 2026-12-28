#!/bin/sh
# Runs every test (about 4 minutes)
python3 grif.py > grif.txt; python3 seis.py 178871420 qlp > seis.txt; python3 seis28.py > seis28.txt; python3 final28.py > final28.txt; python3 plant2.py > plant2.txt
