#!/bin/bash
# Fetches the data and runs everything (about 10 minutes)
python3 getbin.py        # Gaia DR4 orbits of bright giants, 8 parts; repeat single parts with: python3 getbin.py 6
python3 pre.py           # size ratio and mass function
python3 galex.py g.csv   # GALEX brightness
python3 uvb.py > uvb.txt; python3 rob.py > rob.txt
