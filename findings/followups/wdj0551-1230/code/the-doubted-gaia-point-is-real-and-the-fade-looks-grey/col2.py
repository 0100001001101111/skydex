"""Direct colour test with Gaia BP and RP: share of light left, summed over passes, against grey and normal dust; same sums at normal light as control"""
import numpy as np
from ana_tools import load,S
w=load('gp/%s.csv'%S); m=w[w.g_obs_time>2000]; q=w[(w.g_obs_time<2000)&w.bp_flux.notna()&w.rp_flux.notna()]; g=(q.g_flux/m.g_flux.median()).values; rng=np.random.default_rng(1)
clean=m[(m.rp_flux<2.2*m.rp_flux.median())&m.bp_flux.notna()&m.rp_flux.notna()]; B,R=clean.bp_flux.values,clean.rp_flux.values; b0,r0=np.median(B),np.median(R)
b,r=(q.bp_flux/b0).values,(q.rp_flux/r0).values; print('passes',len(q),'mean share G %.3f BP %.3f RP %.3f'%(g.mean(),b.mean(),r.mean()))
def sim(k,n=20000):
    A=-2.5*np.log10(g); i=rng.integers(0,len(B),(n,len(q))); db,dr=B[i]/b0-1,R[i]/r0-1; return (10**(-.4*A*(.59/.505)**k)+db).mean(1),(10**(-.4*A*(.59/.77)**k)+dr).mean(1)
o=b.mean()-r.mean()
for nm,k in (('grey',0),('normal dust',1.5),('very small grains',3)):
    x,y=sim(k); d=x-y; print('%-18s expected BP %.3f RP %.3f, BP-RP %.3f +- %.3f; measured %.3f, %.1f sigma, share beyond %.3f'%(nm,x.mean(),y.mean(),d.mean(),d.std(),o,(o-d.mean())/d.std(),(d>=o).mean()))
