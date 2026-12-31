"""ASAS-SN, OGLE-LMC-ECL-20045: is a smaller dip only a shifted clock? Shift of each pair fitted per year (g light)."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): import asas as A
import numpy as np
from scipy.optimize import minimize_scalar
for x in range(8370,11200,365):
    best=max((A.run(x,x+365,'g',d,0)[0],d) for d in np.arange(-.08,.081,.01)*1.0397); b2=max((A.run(x,x+365,'g',0,d)[1],d) for d in np.arange(-.04,.041,.005)*5.659); print('%.1f A best %.0f%% at %+.0f min; B best %.0f%% at %+.0f min'%(1995.8+(x+182)/365.25,100*best[0],best[1]*1440,100*b2[0],b2[1]*1440))
