#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python swing2.py tyc > all_visits.txt; python swing2.py tyc 25 > no_bad_visit.txt; python swing2.py tyc 24 25 > no_pair.txt
python badvisit.py > bad.txt; python theirs.py > theirs.txt; python light.py > light.txt
