"""Do the Gaia speeds of the bright star follow the 9-day eclipse clock? Phase is fixed by TESS; only the size K and its sign are free. Outer orbit from Gaia's positions (size, sign and mean speed free). Student-t noise."""
import numpy as np,pandas as pd
from scipy.optimize import minimize
from lc import P,T0
r=pd.read_csv('gp/rv.csv'); r=r[r.radial_velocity.notna()]; r['t']=r.obs_time_rv+2455197.5-2457000
Po,Tp,e,w=1382.79,2457936.875-2457000+20.357,.0839,np.radians(304.848)
def outer(t): M=2*np.pi*(t-Tp)/Po; E=M.copy(); [E:=M+e*np.sin(E) for _ in range(30)]; f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w)+e*np.cos(w)
def nll(p,t,v,s,per,ecc,nu=3):
    ph=2*np.pi*(t-T0)/per; m=p[0]+p[1]*outer(t)-p[2]*np.sin(ph)+(p[4]*np.cos(ph) if ecc else 0); S=np.hypot(s,np.exp(p[3])); return ((nu+1)/2*np.log1p(((v-m)/S)**2/nu)+np.log(S)).sum()+.02*p[3]**2
def fit(t,v,s,per=P,ecc=False,inner=True):
    b=None
    for K in ((-25,-10,10,25) if inner else (0,)):
        for Ko in (-12,12):
            f=(lambda p:nll(np.r_[p[:2],p[2] if inner else 0,p[3],p[4]],t,v,s,per,ecc)); o=minimize(f,[-15,Ko,K,1.5,0],method='Nelder-Mead',options=dict(maxiter=4000,xatol=.01,fatol=.001)); b=o if b is None or o.fun<b.fun else b
    return b
if __name__=='__main__':
    ok=r.rv_validity_flag.astype(str)=='True'
    for nm,m in (('valid',ok),('valid, probability of outlier < 0.5',ok&(r.rv_outlier_probability<.5)),('all but -935',r.radial_velocity>-900)):
        t,v,s=r.t[m].values,r.radial_velocity[m].values,r.raw_radial_velocity_error[m].values; a,b,c=fit(t,v,s,inner=False),fit(t,v,s),fit(t,v,s,ecc=True); print('%s N %d: no 9-day %.2f | phase from eclipses: gain in 2lnL %.1f, K %.1f, outer %.1f, noise %.1f | phase free: gain %.1f, sin %.1f cos %.1f'%(nm,len(t),a.fun,2*(a.fun-b.fun),b.x[2],b.x[1],np.exp(b.x[3]),2*(a.fun-c.fun),c.x[2],c.x[4]))
    m=ok; t,v,s=r.t[m].values,r.radial_velocity[m].values,r.raw_radial_velocity_error[m].values; a=fit(t,v,s,inner=False).fun; g=np.random.default_rng(1); z=[]
    for i in range(120): per=g.uniform(6,14); z.append((2*(a-fit(t,v,s,per).fun)))
    print('120 random periods 6-14 d, fixed phase: gain median %.1f, 95%% %.1f, max %.1f'%(np.median(z),np.percentile(z,95),max(z)))
