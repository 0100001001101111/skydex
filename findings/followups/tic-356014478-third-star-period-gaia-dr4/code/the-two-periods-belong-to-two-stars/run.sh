#!/bin/bash
# needs numpy, scipy, astropy; eem.txt is E. Mamajek's table of dwarf stars (pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt)
export OPENBLAS_NUM_THREADS=1
python3 who.py; python3 etv.py; python3 model.py; python3 check.py; python3 pix.py; python3 sky.py
