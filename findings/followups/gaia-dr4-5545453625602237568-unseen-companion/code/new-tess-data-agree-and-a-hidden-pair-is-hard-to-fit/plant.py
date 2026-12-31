"""1) how much of a planted signal survives the slow-trend removal; 2) same fit at wrong periods; 3) fast rhythm of a hidden close pair: strongest cycle 0.10-0.75 d, and planted ones"""
import numpy as np,pandas as pd,tess
from concurrent.futures import ProcessPoolExecutor as PE
from astropy.timeseries import LombScargle
P,T0=tess.P,tess.T0; SS=[7,8,34,35,61,88,109,110,111]
def job(s):
    T,G=tess.lc(s); g,e,TT,ff,q,sg=tess.fit(s); o=[]; rng=np.random.default_rng(s)
    H=lambda p:sum(c*f(k*2*np.pi*(T-T0)/p) for c,(k,f) in zip(g/1e3,[(1,np.cos),(1,np.sin),(2,np.cos),(2,np.sin),(3,np.cos),(3,np.sin)]))
    clean=G/(1+H(P)); p2=2*np.pi*(T-T0)/P; a=tess.fit((T,clean*(1+1e-3*(-1.0*np.cos(p2)+1.3*np.cos(2*p2)))))[0]
    w=[]
    for x in np.r_[np.linspace(2.4,3.1,8),np.linspace(3.9,5.2,8)]: w.append(tess.fit((T,G),Pp=x)[0])
    return s,a,np.array(w),TT,q
if __name__=='__main__':
    with PE(9) as ex: R=list(ex.map(job,SS))
    A=np.array([r[1] for r in R]); print('planted cos1 -1.00, cos2 +1.30 -> found %.2f +- %.2f, %.2f +- %.2f'%(A[:,0].mean(),A[:,0].std()/3,A[:,2].mean(),A[:,2].std()/3))
    W=np.array([r[2] for r in R]).mean(0); a1,a2=np.hypot(W[:,0],W[:,1]),np.hypot(W[:,2],W[:,3]); print('wrong periods, nine sectors together: once-per-orbit size mean %.2f max %.2f; twice mean %.2f max %.2f ppt'%(a1.mean(),a1.max(),a2.mean(),a2.max()))
    T=np.concatenate([r[3] for r in R]); q=np.concatenate([r[4]/1 for r in R])*1e3; ws=np.concatenate([np.full(len(r[4]),1.4826*np.median(abs(r[4]))*1e3) for r in R]); np.savez('res.npz',T=T,q=q,s=ws,sec=np.concatenate([np.full(len(r[3]),r[0]) for r in R]))
    # semi-coherent: power summed over sectors, insensitive to phase
    f=np.arange(1/.4,1/.045,.004)   # signal of a pair of period Pin is at 2/Pin: Pin 0.09 to 0.8 d
    def spec(add=None):
        S=0; Z=0
        for r in R:
            y=r[4]*1e3; y=y if add is None else y+add(r[3]); s=1.4826*np.median(abs(y)); m=LombScargle(r[3],y).power(f,normalization='psd',method='fast')*4/len(y); S=S+m*len(y)/s**2; Z+=len(y)/s**2
        return np.sqrt(np.maximum(S/Z,0))
    a=spec(); o=np.argsort(-a)[:1]; bg=np.median(a); print('strongest fast cycle: %.4f d, mean amplitude %.2f ppt; typical noise level %.2f, 99.9%% %.2f'%(1/f[o[0]],a[o[0]],bg,np.percentile(a,99.9)))
    pk=[]; 
    for i in np.argsort(-a): 
        if all(abs(f[i]-f[j])>.05 for j in pk): pk.append(i)
        if len(pk)==6: break
    print('top cycles (d, ppt):',[(round(1/f[i],4),round(a[i],2)) for i in pk])
    rng=np.random.default_rng(2)
    for amp in (.4,.6,.8,1.2):
        n=0
        for _ in range(30): fr=rng.uniform(2/.69,2/.12); b=spec(lambda t:amp*np.cos(2*np.pi*fr*t+1)); k=abs(f-fr)<.05; n+=b[k].max()>a.max()
        print('planted %.1f ppt: above everything seen in %d of 30'%(amp,n))
