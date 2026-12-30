"""SPHEREx: the two episodes (April-May 2025, September-November 2026) against the quiet visits between them (September-November 2025, April-May 2026), in wavelength steps; the same for comparison stars and for shuffled exposures"""
import pandas as pd,numpy as np
d=pd.read_csv('sphot.csv'); rng=np.random.default_rng(3); d['ep']=np.where(d.mjd<60830,0,np.where(d.mjd<61250,1,2)); NM=['Apr-May 2025','quiet','Sep-Nov 2026']
ED=[1.1,1.37,1.64,2.03,2.42,3.0,3.4,3.82,4.2,4.42,4.72,5.05]; d['b']=pd.cut(d.lam,ED,labels=False); d=d.dropna(subset=['b']); d['b']=d.b.astype(int)
def med(x):
    x=np.asarray(x,float)
    if len(x)<3: return np.nan,np.nan
    m=np.median(x); s=max(1.4826*np.median(np.abs(x-m)),.7*np.std(x,ddof=1),.06); return m,1.25*s/len(x)**.5
s=d[d.i==0]; T=[]
for b in range(len(ED)-1):
    q=s[s.b==b]; r=[]; 
    for e in range(3): r+=[*med(q.f[q.ep==e]),int((q.ep==e).sum())]
    T.append((q.lam.mean(),*r))
T=pd.DataFrame(T,columns='um d25 d25_e d25_n quiet quiet_e quiet_n d26 d26_e d26_n'.split()); print('star, mJy'); print(T.round(2).to_string(index=False)); T.round(3).to_csv('spec.csv',index=False)
def two(q,e):
    r=[]
    for lo,hi in((1.1,2.42),(3.82,5.05)):
        z=q[(q.lam>lo)&(q.lam<hi)]; v=[]; w=[]; n=[]
        for b,g in z.groupby('b'):
            m,a=med(g.f[g.ep==e]); m2,a2=med(g.f[g.ep==1])
            if np.isfinite(m) and np.isfinite(m2): v.append(m-m2); w.append(1/(a*a+a2*a2)); n.append(m2)
        r+=[np.average(v,weights=w),sum(w)**-.5,np.average(n,weights=w)] if v else [np.nan]*3
    return r
for e in(0,2):
    r=two(s,e); print('\n%s minus quiet: %+.2f+-%.2f mJy at 1.1-2.4 um (quiet %.2f) = %.1f sigma; %+.2f+-%.2f mJy at 3.8-5.05 um (quiet %.2f) = %.1f sigma'%(NM[e],*r[:3],r[0]/r[1],*r[3:],r[3]/r[4])); C=[]
    for i in sorted(d.i.unique()):
        if i: t=two(d[d.i==i],e); C.append((t[0],t[3])); print('   comparison star %d: %+.2f+-%.2f (of %.2f) and %+.2f+-%.2f (of %.2f)'%(i,*t))
    C=np.array(C); print('   comparison stars, scatter: %.2f and %.2f mJy'%(np.nanstd(C[:,0]),np.nanstd(C[:,1]))); S=[]; y=s[(s.ep==e)|(s.ep==1)]
    for _ in range(1000):
        z=y.copy(); z['ep']=z.groupby('b').ep.transform(lambda x:rng.permutation(x.values)); t=two(z,e); S.append((t[0],t[3]))
    S=np.array(S); print('   1000 shuffled copies: lowest %+.2f below 2.4 um, highest %+.2f beyond 3.8 um'%(np.nanmin(S[:,0]),np.nanmax(S[:,1])))
f=lambda lo,hi:s[(s.lam>lo)&(s.lam<hi)]
from datetime import date,timedelta
print('\nby date'); 
for nm,lo,hi in(('1.1-1.64 um',1.1,1.64),('1.64-2.42 um',1.64,2.42),('2.42-3.82 um',2.42,3.82),('3.82-5.05 um',3.82,5.05)):
    q=f(lo,hi); print(nm,' | '.join('%s %.2f+-%.2f (%d)'%(date(1858,11,17)+timedelta(int(k)),*med(g.f),len(g)) for k,g in q.groupby((q.mjd//10*10+5)) if len(g)>2))
