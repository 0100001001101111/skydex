#!/bin/sh
# Runs every test (about 8 minutes)
python3 ecl.py > ecl.txt; python3 times.py | grep sector > times.txt; python3 tri.py > tri.txt; python3 triprof.py > triprof.txt; python3 check.py > check.txt; python3 seis2.py > seis2.txt; python3 pred.py > pred.txt; python3 gdip.py > gdip.txt; python3 spread.py > spread.txt
