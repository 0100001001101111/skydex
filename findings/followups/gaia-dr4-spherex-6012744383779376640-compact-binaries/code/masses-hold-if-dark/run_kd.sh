#!/bin/sh
# Runs every test (about 3 minutes)
python3 two.py > two.txt; python3 rvonly.py > rvonly.txt; python3 kmass.py > kmass.txt; python3 light.py > light.txt; python3 plantm.py > plantm.txt
