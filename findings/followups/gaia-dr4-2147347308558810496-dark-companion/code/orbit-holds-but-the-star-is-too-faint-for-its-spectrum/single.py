"""Parallax of the star if the orbit is ignored: Gaia DR3 time span (to 2017.41) and all visits, against the published values."""
import numpy as np,post
d=post.data(); print('visit span',d['t'].min(),d['t'].max())
for n,k in [('DR3 span',d['t']<2017.41-2017.5),('all',d['t']<99)]:
    e={x:y[k] for x,y in d.items()}; F=post.Fit(e); p=F.H@e['y']; r=e['y']-F.X@p; print(n,'visits',k.sum(),'parallax %.3f +- %.3f'%(p[2],F.I[2,2]**.5),'chi2 %.0f'%(r*r*F.w).sum())
