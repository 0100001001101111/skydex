#!/bin/bash
# needs numpy, scipy, pandas, astropy; eem.txt is E. Mamajek's table of dwarf stars (pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt)
export OPENBLAS_NUM_THREADS=1
python3 fov.py; python3 ctl.py; python3 koi2.py; python3 indip.py; python3 hosts.py
python3 ground.py; python3 asas.py; python3 speed.py; python3 aper.py
for T in 352804248 423270845 91027771; do python3 lens.py $T; done
