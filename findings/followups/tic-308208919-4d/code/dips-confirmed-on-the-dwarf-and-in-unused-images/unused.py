"""The dips measured only on images that the entry's main light curve leaves out (bright background), in our own photometry; same at 2000 other phases"""
import numpy as np
from dip import *
U={}
for s in SEC:
    a=np.sort(np.genfromtxt(f'src/light_curve_s{s:03d}.csv',delimiter=',',names=True)['bjd_tdb'])-2457000; t=Z[s]['t']; i=np.clip(np.searchsorted(a,t),1,len(a)-1)
    U[s]=np.minimum(abs(t-a[i]),abs(t-a[i-1]))*24>(.3 if Z[s]['cad']>.4 else .12)
def m(shift,used):
    a=b=0; c=set()
    for s in SEC:
        z=Z[s]; g=share(z['t'],float(z['cad']),shift); u=(g>0)&(~U[s] if used else U[s]); 
        if not u.any(): continue
        n=NN[used][s]; y=np.clip(z['S'][u,int(z['iy']),int(z['ix'])]/RESP[s],-5*n,5*n); a-=(g[u]*y).sum()/n**2; b+=(g[u]**2).sum()/n**2; c|=set(np.round((z['t'][u]-T0-shift)/P))
    return a/b,b**-.5,len(c),b
NN={k:{s:1.4826*np.median(np.abs(Z[s]['S'][(~U[s] if k else U[s]),int(Z[s]['iy']),int(Z[s]['ix'])]))/RESP[s] for s in SEC} for k in (True,False)}
rng=np.random.default_rng(4); sh=rng.uniform(.06,P-.06,2000)
for k,n in ((True,'images used by the entry'),(False,'images left out by the entry')):
    d,e,c,_=m(0,k); v=[m(x,k) for x in sh]; z=np.array([a/b for a,b,q,w in v if q>=5]); f=max(1,1.4826*np.median(np.abs(z-np.median(z)))); f2=max(1,z.std()); f=max(f,f2)
    print(n,'(%d images)'%sum((~U[s] if k else U[s]).sum() for s in SEC),'dips %d depth %.1f +- %.1f %% strength %.1f'%(c,100*d/FL,100*e*f/FL,d/e/f),'| other phases tried',len(z),'as strong',(z>=d/e).sum(),'best %.1f'%(z.max()/f))
for s in SEC: print(s,'left out',U[s].sum(),'noise used %.2f left out %.2f'%(NN[True][s],NN[False][s]),'dips',sorted(set(np.round((Z[s]['t'][U[s]&(share(Z[s]['t'],float(Z[s]['cad']),0)>0)]-T0)/P).astype(int))))
