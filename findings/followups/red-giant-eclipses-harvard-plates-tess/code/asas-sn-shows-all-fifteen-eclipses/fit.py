"""Shape, date and period of the eclipses from ASAS-SN alone (starting near the entry's values), errors from resampling whole orbits;
and a robust check: median over eclipses, so that one bad night cannot make a signal"""
import csv,numpy as np,pandas as pd
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor as PE
CAT=[r for r in csv.DictReader(open('ent/rg_catalog.csv'))]
trap=lambda x,T,e:np.clip((T/2-abs(x))/np.maximum(e,1e-3),0,1)
def run(r):
    g=pd.read_csv('n_%s.csv'%r['no']); P0,T0,L=float(r['period_d']),float(r['tess_mid_bjd']),float(r['tess_length_d']); t=g.t.values; m=g.r.values; b=(g.band=='g').values; s=1.4826*np.median(abs(m)); span=np.ptp(t); c0=np.round((t.mean()-T0)/P0); Tm=T0+c0*P0
    cyc=np.round((t-Tm)/P0); S=min(.25*P0,3*L+2)
    near=abs(((t-Tm)/P0+.5)%1*P0-P0/2)<S; t,m,b,cyc=t[near],m[near],b[near],cyc[near]
    def f(p,t,m,b,cyc,w):
        dT,dP,lT,fe,d1,d2,z=p; T=np.exp(lT); fe=1/(1+np.exp(-fe)); x=t-Tm-dT-cyc*(P0+dP*1e-2); q=(m-z*.01-np.where(b,d1,d2)*trap(x,T,fe*T/2))/s
        return np.sum(w*2*(np.sqrt(1+q*q/2)-1)*2)+.5*(dT/(.5*L+.5))**2+.5*(np.log(T/L)/.7)**2+.5*(fe/1)**2*0+ .05*p[3]**2
    def sol(w,st=None):
        best=None
        for a in ([-.3*L,0,.3*L] if st is None else [None]):
            x0=[a,0,np.log(L),0,.1,.1,0] if st is None else st
            o=minimize(f,x0,args=(t,m,b,cyc,w),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-4,fatol=1e-3,initial_simplex=np.array([x0]+[np.array(x0)+np.eye(7)[i]*[.2*L,.2*P0/span*10,.3,1,.05,.05,.3][i] for i in range(7)])))
            if best is None or o.fun<best.fun: best=o
        return best
    o=sol(np.ones(len(t))); u=np.unique(cyc); rng=np.random.default_rng(int(r['no'])); B=[]
    for _ in range(30):
        k=rng.integers(0,len(u),len(u)); cnt=pd.Series(k).value_counts(); w=np.array([cnt.get(i,0) for i in range(len(u))])[np.searchsorted(u,cyc)]; B.append(sol(w.astype(float),list(o.x)).x)
    B=np.array(B); e=1.4826*np.median(abs(B-np.median(B,0)),0); p=o.x; P=P0+p[1]*1e-2
    # Gaia date: giant in front, moved to this epoch with the refined period
    G=float(r['gaia_giant_in_front_bjd']); GP=float(r['gaia_period_d']); mid=Tm+p[0]; dg=mid-G-np.round((mid-G)/P)*P
    # robust test: median over eclipses against the same at other phases
    g2=pd.read_csv('n_%s.csv'%r['no'])
    def rob(T1):
        x=((g2.t-T1)/P0+.5)%1*P0-P0/2; q=g2[abs(x)<max(L,.8)*.42]; c=q.groupby(np.round((q.t-T1)/P0)).r.median(); return c.median() if len(c)>2 else np.nan,(c>0).mean() if len(c) else np.nan,len(c)
    R=rob(T0); h=max(L,.8)/P0; C=np.array([rob(T0+a*P0)[0] for a in np.arange(1.3*h,1-1.3*h,h/2)]); C=C[np.isfinite(C)]
    return r['no'],r['name'],mid,e[0],P,e[1]*1e-2,np.exp(p[2]),np.exp(p[2])*e[2],p[4],e[4],p[5],e[5],dg,R[0],np.std(C),C.max(),R[1],R[2],mid+np.ceil((2461406.5-mid)/P)*P,np.hypot(e[0],e[1]*1e-2*(2461406.5-mid)/P)
if __name__=='__main__':
    with PE(9) as ex: X=list(ex.map(run,CAT))
    d=pd.DataFrame(X,columns='no name mid mid_err period period_err length length_err depth_g dg_err depth_V dV_err minus_gaia_d median_depth ctl_rms ctl_max share_faint n_ecl next_mid next_err'.split()); d.to_csv('fit.csv',index=False)
    c=pd.read_csv('ent/rg_catalog.csv'); d['entry_len']=c.tess_length_d; d['tess_depth']=c.tess_depth_mag; d['dP']=d.period-c.period_d; d['next_entry']=c.next_mid_bjd
    pd.set_option('display.width',250); print(d[['no','name','period','period_err','dP','length','length_err','entry_len','depth_g','dg_err','depth_V','tess_depth','minus_gaia_d','mid_err']].round(4).to_string(index=False)); print(d[['no','name','median_depth','ctl_rms','ctl_max','share_faint','n_ecl','next_mid','next_err','next_entry']].round(3).to_string(index=False))
