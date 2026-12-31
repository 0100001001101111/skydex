"""1) slow motion of the visible star; 2) 246132219 at twice the period; companion size and mass; 3) swings expected if the visible star were the eclipsed one; 4) eccentric orbit for 211786195"""
import pandas as pd,numpy as np
from scipy.optimize import brentq,least_squares
C=pd.read_csv('ent/catalog.csv').set_index('epic')
def rv(e):
    d=pd.read_csv('gp/%d_rv.csv'%e); d=d[(d.rv_validity_flag.astype(str).str.lower()=='true')&d.radial_velocity.notna()].sort_values('obs_time_rv'); return d.obs_time_rv.values+2455197.5,d.radial_velocity.values,d.radial_velocity_error.values
for e in (247590385,249894540,250109480,246110750):
    t,v,s=rv(e); print(e,'velocity by date:',' '.join('%d:%.0f+-%.0f'%(a-2456000,b,c) for a,b,c in zip(t,v,s)))
    # long periods, circular; best improvement against shuffled values
    def best(v):
        w=1/s; f=1/np.exp(np.linspace(np.log(20),np.log(4000),1500)); c0=((v-np.average(v,weights=w**2))**2*w**2).sum(); m=(1e9,0,0)
        for q in f:
            X=np.c_[np.ones(len(t)),np.cos(2*np.pi*q*t),np.sin(2*np.pi*q*t)]*w[:,None]; b,*_=np.linalg.lstsq(X,v*w,rcond=None); c=((v*w-X@b)**2).sum()
            if c<m[0]: m=(c,1/q,np.hypot(b[1],b[2]))
        return c0,m
    c0,m=best(v); rng=np.random.default_rng(1); z=[]
    for _ in range(40): i=rng.permutation(len(v)); z.append(best(v[i])[1][0])
    print('   flat chi2 %.0f; best slow circular orbit %.0f d, K %.1f, chi2 %.0f; shuffled best chi2 median %.0f lowest %.0f'%(c0,m[1],m[2],m[0],np.median(z),min(z)))
e=246132219; t,v,s=rv(e); P,T=C.period_d[e],C.main_eclipse_bjd_tdb[e]
for nm,Q in (('P',P),('2P',2*P)):
    X=np.c_[np.ones(len(t)),np.sin(2*np.pi*(t-T)/Q)]/s[:,None]; b,*_=np.linalg.lstsq(X,v/s,rcond=None); print(e,nm,'chi2 %.0f'%((v/s-X@b)**2).sum(),'K %.1f'%-b[1])
# blind period search, circular with free phase
f=np.arange(1/40,1/1.5,2e-5); ch=[]; 
for q in f:
    X=np.c_[np.ones(len(t)),np.cos(2*np.pi*q*t),np.sin(2*np.pi*q*t)]/s[:,None]; b,*_=np.linalg.lstsq(X,v/s,rcond=None); ch.append(((v/s-X@b)**2).sum())
ch=np.array(ch); print('   blind search best P %.4f chi2 %.0f; near the eclipse period %.0f; share of periods as good as that %.4f'%(1/f[ch.argmin()],ch.min(),ch[abs(1/f-P)<.003].min(),(ch<=ch[abs(1/f-P)<.003].min()).mean()))
G=6.674e-11; Ms=1.989e30
def K1(m1,m2,P,i=1): return (2*np.pi*G/(P*86400))**(1/3)*m2*i/(m1+m2)**(2/3)*Ms**(1/3)/1e3
for K in (21.5,25.0,28.5): print('   K %.1f -> companion %.3f Suns (star 1.15)'%(K,brentq(lambda m:K1(1.15,m,P)-K,.001,2)))
print('   radius from depth 2.9%%: %.2f Suns (star 1.38)'%(1.38*.029**.5))
for e,m1 in ((249894540,.8),(247590385,.7)): print(e,'swing expected for the eclipsed star, pair of %.1f + 0.3 / + equal: %.0f / %.0f km/s'%(m1,K1(m1,.3,C.period_d[e]),K1(m1,m1,C.period_d[e])))
