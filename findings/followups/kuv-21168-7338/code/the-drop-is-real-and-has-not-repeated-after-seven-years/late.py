"""Late 2026 in ASAS-SN: October-December against January-September of the same year, every year, per camera, for star, comparison stars and hot stars. Only nights within one camera are compared."""
import pandas as pd,numpy as np
from astropy.time import Time
S='2274129833990167680'; o=pd.read_csv('asassn_nightly.csv'); ids=[c for c in o if c not in('camera','n')]
hot=['2273302382771505024','2276592430799302912','2274076297221555968']; t=Time(o.n.values,format='mjd').decimalyear; o['y']=t.astype(int); o['p']=t%1
def me(x): x=x.dropna(); return x.median(),1.253*1.4826*(x-x.median()).abs().median()/max(1,len(x))**.5,len(x)
R=[]
for cam in('br','bB','cB','bs','bC'):
    for y in range(2018,2027):
        q=o[(o.camera==cam)&(o.y==y)]; A,B=q[q.p>=.75],q[q.p<.75]; r={}
        for i in ids:
            a,b=me(A[i]),me(B[i])
            if min(a[2],b[2])>=5: r[i]=(a[0]-b[0],np.hypot(a[1],b[1]),a[2],b[2])
        if S not in r: continue
        cs=[v[0] for k,v in r.items() if k!=S and k not in hot]
        print(cam,y,'star %+.3f+-%.3f (%d,%d)'%r[S],'| comparison rms %.3f max %.3f'%(np.sqrt(np.mean(np.square(cs))),max(map(abs,cs))),'| hot',' '.join('%+.3f'%r[h][0] if h in r else '-' for h in hot)); R.append((cam,y,*r[S],np.sqrt(np.mean(np.square(cs))),max(map(abs,cs)),*[r[h][0] if h in r else np.nan for h in hot]))
pd.DataFrame(R,columns='camera year star err n_late n_early comp_rms comp_max hot1 hot2 hot3'.split()).round(4).to_csv('late.csv',index=False)
z=o[(o.y>=2026)]; m=z.assign(m=(z.p*12).astype(int)+1).groupby(['camera','m'])[ids].agg('median'); k=z.assign(m=(z.p*12).astype(int)+1).groupby(['camera','m'])[S].count(); hh=[h for h in hot if h in m]
print('2026 by month: star, comparison spread, hot stars'); print(pd.concat([m[S].rename('star'),k.rename('n'),m[[c for c in ids if c!=S and c not in hot]].std(axis=1).rename('comp_sd'),m[hh].rename(columns=lambda c:'hot'+str(hot.index(c)+1))],axis=1).round(3).to_string())
d=pd.DataFrame(R,columns='camera year star err n_late n_early comp_rms comp_max hot1 hot2 hot3'.split()); q=d[(d.year<2026)&(d.year>2018)]; l=d[d.year==2026]; w=1/(l.err**2+l.comp_rms**2)
print('quiet years: %d values, rms %.3f, %+.3f to %+.3f | 2026, both cameras %+.3f +- %.3f'%(len(q),(q.star**2).mean()**.5,q.star.min(),q.star.max(),(l.star*w).sum()/w.sum(),w.sum()**-.5))
