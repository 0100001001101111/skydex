#!/bin/sh
# Runs every test (about 3 minutes)
python3 b16.py > b16.txt; python3 t16.py > t16.txt
