"""Radius of the giant from its distance, brightness and temperature (no orbit used), against the light-curve radius. And the single deep dip of 6721."""
import csv,numpy as np
from fold import *
G={r['source_id']:r for r in csv.DictReader(l for k,l in enumerate(open('g4.csv')) if k==0 or not l.startswith('solution_id'))}
SHR={'5920':.345,'5199':.116,'5833':.175,'1649':0,'6721':0}
for i in SH:
    r=G[i];f=lambda k:float(r[k] or 'nan');w=f('parallax')-f('tentative_parallax_bias');T,A=f('teff'),f('ag');d=T-5772;BC=.06+6.731e-5*d-6.647e-8*d**2+2.859e-11*d**3-7.197e-15*d**4
    t,B=load(i);y=B['g'][0];g=np.nanpercentile(y,8)+f('phot_g_mean_mag')-np.nanmedian(y)*0
    M=g+5*np.log10(w/100)-A;L=10**(-.4*(M+BC-4.74))*(1-SHR[SH[i]]);R=np.sqrt(L)*(5772/T)**2
    print(i,'parallax %.3f+-%.3f Teff %.0f A_G %.2f logg %.2f [M/H] %s l,b %.0f %.0f: giant L %.0f Lsun, R %.1f Rsun; class %s'%(w,f('parallax_error'),T,A,f('logg'),r['mh'],f('l'),f('b'),L,R,r['phot_variable_best_class']))
i='6721476350561446784';o=N[i];t,B=load(i);u=(t-tconj(o))/o['period'];y=B['g'][0]
for c in np.unique(np.floor(u)):
    for a,b in((.4,.62),(.93,1.07)):
        k=(u-c>=a)&(u-c<b)&np.isfinite(y)
        if k.any():print('  orbit %d phase %.2f-%.2f: n %d, G offset %.2f to %.2f'%(c,a,b,k.sum(),y[k].min(),y[k].max()),(u[k]-c).round(2)[:8])
