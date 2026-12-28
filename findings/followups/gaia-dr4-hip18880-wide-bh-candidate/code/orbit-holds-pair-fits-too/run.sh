#!/bin/sh
# Runs every test (about 8 minutes)
python3 wide.py > wide.txt; python3 prof.py P > profP.txt; python3 prof.py M > profM.txt; python3 lum.py > lum.txt; python3 speed.py > speed.txt; python3 plantw.py > plantw.txt; python3 seis.py 238926625 qlp > seis.txt; python3 halves.py > halves.txt
