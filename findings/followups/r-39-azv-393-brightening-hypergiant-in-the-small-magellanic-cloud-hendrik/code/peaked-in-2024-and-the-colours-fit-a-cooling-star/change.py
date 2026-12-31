"""R 39: Paschen and calcium lines in Gaia spectra by year against X-shooter 2020."""
import numpy as np
from rvs import g,T,Y,w,fl,norm
i=(w>8465)&(w<8700); X=np.interp(g,w[i]*1.000275,norm(w[i]*1.000275,fl[i])); v=150/299792.458
pas=[8504.8,8547.7,8600.75,8667.4]; F=lambda y:sum((1-y[...,np.abs(g-l*(1+v))<9]).sum(-1) for l in pas[:1]+pas[2:]); 
E=[(2014,2015.7),(2015.7,2017),(2017,2018),(2018,2019),(2019,2020.2)]
for a,b in E: q=F(Y[(T>=a)&(T<b)]); print('%.1f-%.1f n %d hydrogen lines 8505+8601+8667: %.2f +- %.2f A'%(a,b,len(q),q.mean(),q.std(ddof=1)/len(q)**.5))
q=F(Y); p=np.polyfit(T-2017,q,1,cov=True); print('trend %.2f +- %.2f A per year; X-shooter 27 Oct 2020: %.2f A'%(p[0][0],p[1][0,0]**.5,F(X)))
# colour: star of fixed light output that swells and cools (black body), against a fixed star plus cool/gas light
