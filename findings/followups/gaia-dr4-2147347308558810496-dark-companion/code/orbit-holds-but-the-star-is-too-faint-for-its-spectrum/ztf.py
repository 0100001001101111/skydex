import pandas as pd,numpy as np
from astropy.timeseries import LombScargle as LS
d=pd.read_csv('ztf.csv'); d=d[(d.catflags==0)]; print(d.groupby('oid').agg(n=('mag','size'),m=('mag','median'),ra=('ra','median'),dec=('dec','median'),b=('filtercode','first')))
rng=np.random.default_rng(1)
for b in('zg','zr','zi'):
    x=d[d.filtercode==b].copy(); 
    if len(x)<30: continue
    x['mag']-=x.groupby('oid').mag.transform('median'); x=x[abs(x.mag)<5*1.4826*x.mag.abs().median()]; fr=np.arange(.01,6,1/x.mjd.max()*0+1e-4); p=LS(x.mjd,x.mag,x.magerr).power(fr); s=[LS(x.mjd,rng.permutation(x.mag.values),x.magerr).power(fr[::3]).max() for _ in range(20)]; print(b,len(x),'scatter %.4f quoted %.4f'%(1.4826*x.mag.abs().median(),x.magerr.median()),'best period %.4f d power %.4f shuffled max %.4f'%(1/fr[p.argmax()],p.max(),max(s)))
    y=x.groupby((x.mjd//365.25).astype(int)).mag.median(); print('  yearly',np.round(y.values,4))
