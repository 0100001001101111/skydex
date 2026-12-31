"""Gaia epoch speeds at the period of the dips (circular orbit, clock fixed by TESS): size of the swing, against 2,000 other periods with the same treatment"""
import numpy as np,pandas as pd
from ground import C,S
for tic,s in S.items():
    d=pd.read_csv(f'd/{s}_EPOCH_PARAMETERS_RVS_SINGLE.csv'); v=d.radial_velocity.values; e=d.radial_velocity_error.values; t=d.obs_time_rv.values-1802.5; val=d.rv_validity_flag.astype(str).str.lower().eq('true').values
    for nm,ok in (('valid',val),('all with a speed',np.isfinite(v)&np.isfinite(e)&(e>0))):
        ok=ok&np.isfinite(v)&np.isfinite(e); 
        if ok.sum()<8: print(tic,nm,ok.sum(),'speeds: too few'); continue
        def K(P,T0,free=False):
            h=2*np.pi*(t[ok]-T0)/P; A=np.c_[-np.sin(h),np.ones(ok.sum())]
            if free: A=np.c_[A,np.cos(h)]
            j=1.0
            for _ in range(3):
                w=1/(e[ok]**2+j**2-1)**.5; q=np.linalg.lstsq(A*w[:,None],v[ok]*w,rcond=None)[0]; r=(v[ok]-A@q)*w; r=np.clip(r,-3,3); f=max(1,(r@r/(len(r)-A.shape[1]))**.5)
            cv=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); c0=(((v[ok]-np.average(v[ok],weights=w**2))*w)**2).sum(); c1=(((v[ok]-A@q)*w)**2).sum(); return q[0],cv[0,0]**.5*f,c0-c1,c1/(len(r)-A.shape[1])
        P,T0=C.period_d[tic],C.t0_bjd_tdb[tic]-2457000; k=K(P,T0); r=np.random.default_rng(1); z=np.array([K(p,T0+p*u)[0] for p,u in zip(r.uniform(.8*P,1.25*P,2000),r.uniform(0,1,2000))]); print(tic,nm,ok.sum(),'speeds, typical error %.1f'%np.median(e[ok]),'swing %.1f +- %.1f km/s, chi2 gain %.1f, rest per point %.2f; other periods scatter %.1f, as large %.3f'%(*k,z.std(),(z>=k[0]).mean()))
