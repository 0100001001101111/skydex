#!/bin/bash
# the whole result again for other ways of making the SuperWASP light (light.py writes bins.npz each time) -> settings.txt
export OPENBLAS_NUM_THREADS=1; PY=${PY:-python}; : > settings.txt
for c in "TAMFLUX2 0" "TAMFLUX2 8" "TAMFLUX2 15" "FLUX2 4" "FLUX2 8"; do $PY -W ignore light.py $c >/dev/null; cp bins.npz "b_${c// /_}.npz"; done
$PY -W ignore light.py TAMFLUX2 4 >/dev/null; cp bins.npz b_TAMFLUX2_4.npz
one(){ mkdir -p s_$1$2; echo "$1 bad-night limit $2: $(BINS=b_$1.npz BAD=$2 OUT=s_$1$2 $PY -W ignore joint.py | sed -n '2,18p' | awk '{printf "%s:%s ",$3,$7}')"; }
export -f one; export PY
for b in TAMFLUX2_0 TAMFLUX2_4 TAMFLUX2_8 TAMFLUX2_15 FLUX2_4 FLUX2_8; do for l in 30 40 60; do echo $b $l; done; done | xargs -P 6 -L1 bash -c 'one $0 $1' | sort > settings.txt; rm -r s_*; cat settings.txt
