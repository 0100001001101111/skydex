"""More cycles in the TESS data, after removing the two known ones; false alarm level from shuffled light curves"""
import numpy as np
from freq import F,tess,ztf,lsq,power,amp,test
from astropy.timeseries import LombScargle
rng=np.random.default_rng(3)
def power(t,r,e,g): return 2*np.sqrt(np.maximum(LombScargle(t,r).power(g,method="fast",assume_regular_frequency=True,normalization="psd"),0)/len(t))
for k,secs in (('4567',(79,)),('4567',(52,)),('4607',(79,80)),('8588',(75,))):
    X=tess(k,secs); t=np.concatenate([X[s][0] for s in X]); y=np.concatenate([X[s][1] for s in X]); e=np.concatenate([X[s][2] for s in X]); T=max(np.ptp(X[s][0]) for s in X); top=71 if 52 in secs else 100; g=np.arange(8,top,.25/np.ptp(t) if len(X)==1 else .1/T); fs=list(F[k])
    r=lsq(t,y,e,fs)[1]; m=[max(power(t,rng.permutation(r),e,g)) for _ in range(12)]; print(k,secs,'n',len(t),'highest peak in shuffled data %.2f ppt'%max(m))
    for i in range(4):
        r=lsq(t,y,e,fs)[1]; p=power(t,r,e,g); j=p.argmax(); f=g[j]; print('   next cycle %.3f/d = %.3f min, %.2f ppt (f1+-1/T blend: %s; 2f1=%.3f)'%(f,1440/f,p[j],min(abs(f-x) for x in fs)<1.2/T,2*F[k][0])); fs.append(f)
    if k=='4567': a=test(t,y,e,list(F[k])+[2*F[k][0]],19.518668552785233); print('   73.78 min cycle: %.2f ppt, %.1f x noise'%a[:2])
Z=ztf('4567')
for b in ('zg','zr','zi'): t,y,e=Z[b]; a,c=F['4567']; print('4567',b,'second cycle after removing the first: %.1f mmag, %.1f x noise, share of nearby as high %.4f'%test(t,y,e,[a,1.0027379,2.0054758],c))
