#!/bin/bash
# run after fetch.sh, in this order. Needs gcc, numpy, scipy, pandas, astropy. About one minute.
gcc -O2 -shared -fPIC -o tb.so ent/three_body_model.c -lm; python3 make_path.py; gcc -O2 -shared -fPIC -o path.so path.c -lm
python3 gaia_ecl.py > gaia_ecl.txt; python3 passes.py > passes.txt; python3 depth.py > depth.txt; python3 shape.py > shape.txt; python3 shape2.py > shape2.txt
python3 sky2.py > sky2.txt; python3 both.py > both.txt; python3 plant.py > plant.txt
python3 light.py > light.txt; python3 height.py > height.txt; python3 joint.py > joint.txt; python3 predict.py > predict.txt; python3 plot.py > plot.txt
