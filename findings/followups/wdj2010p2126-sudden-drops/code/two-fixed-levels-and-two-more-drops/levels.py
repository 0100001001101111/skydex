"""Levels, drop dates and a blind drop search (star and neighbours) from the nightly ZTF values made by ztf.py."""
import pandas as pd,numpy as np,os
from scipy.optimize import least_squares
B=[b for b in 'gr' if os.path.exists(f'star_{b}.csv')]; S={b:pd.read_csv(f'star_{b}.csv') for b in B}
W=dict(faint_2018_19=(58200,58905),bright_2020_21=(59040,59519),faint_Nov2021=(59521,59660),bright_2022=(59700,59892),faint_Nov2022=(59896,59915),bright_2023=(60040,60117),faint_2023=(60134,60220),bright_2024=(60400,60464),faint_2024_25=(60470,60800),bright_2025=(60930,60970))
def med(b,w,sea=None):
    x=S[b][S[b].night.between(*w)].c.values
    if len(x)<3: return np.nan,np.nan,len(x)
    return np.median(x),1.2533*1.4826*np.median(abs(x-np.median(x)))/len(x)**.5,len(x)
print('level windows: median, error, nights'); L={}
for k,w in W.items(): L[k]={b:med(b,w) for b in B}; print('%-15s'%k,*['%s %.3f +- %.3f (%d)'%((b,)+L[k][b]) for b in B])
for t in('bright','faint'):
    for b in B:
        v=np.array([L[k][b][:2] for k in W if k.startswith(t)]); print(t,b,'spread between windows %.3f'%np.nanstd(v[:,0],ddof=1))
print('drops: last bright night, first faint night, linear ramp fit (start, length)')
for nm,(a,b0) in dict(Nov2021=(59400,59560),Nov2022=(59800,59920),Jul2023=(60045,60215),Jun2024=(60400,60560)).items():
    X=[S[b][S[b].night.between(a,b0)] for b in B]
    def mod(p,t,i): return p[2+2*i]+p[3+2*i]*np.clip((t-p[0])/max(p[1],.1),0,1)
    best=None
    for t0 in np.arange(a+30,b0-15,1.):
        for w in(.5,2,4,7,10,14,20,30):
            c=0
            for i,x in enumerate(X):
                f=np.clip((x.night.values-t0)/w,0,1); A=np.c_[np.ones(len(x)),f]; q=np.linalg.lstsq(A,x.c.values,rcond=None)[0]; c+=np.sum(((x.c.values-A@q)/.03)**2)
            if best is None or c<best[0]: best=(c,t0,w)
            L.setdefault('g'+nm,[]).append((c,t0,w))
    ok=np.array(L['g'+nm]); red=best[0]/(sum(len(x) for x in X)-6); ok=ok[ok[:,0]<best[0]+red*2.3]; hi=ok[:,1]+ok[:,2]
    print(nm,'best start MJD %.0f length %g d; allowed start %.0f..%.0f, end %.0f..%.0f, length up to %g d'%(best[1],best[2],ok[:,1].min(),ok[:,1].max(),hi.min(),hi.max(),ok[:,2].max()))
# blind search: median of 40 days after minus 40 days before, same time in all bands, at least 5 nights each side
def drops(T,thr=.09):
    g=np.arange(58210,60960,2.); D=[]
    for t,c in T:
        D.append([ (np.median(c[(t>=q+4)&(t<q+44)])-np.median(c[(t>q-44)&(t<=q-4)])) if ((t>=q+4)&(t<q+44)).sum()>4 and ((t>q-44)&(t<=q-4)).sum()>4 else np.nan for q in g])
    D=np.array(D); m=D.min(0) if len(D)>1 else D[0]; o=[]; m2=np.where(np.isfinite(m),m,-9)
    while m2.max()>=thr: i=m2.argmax(); o.append((int(g[i]),round(float(m2[i]),3))); m2[abs(g-g[i])<60]=-9
    return sorted(o),np.nanmax(m)
print('blind search, star:',drops([(S[b].night.values,S[b].c.values) for b in B]))
N={b:pd.read_pickle(f'N_{b}.pkl') for b in B}; M={b:pd.read_pickle(f'm_{b}.pkl') for b in B}
res=[]
for o,r in M['g'][(M['g'].m.between(15,20))&(M['g'].n>300)&(M['g'].sep>1)].iterrows():
    T=[]
    for b in B:
        if b=='g': oo=o
        else:
            q=np.hypot((M[b].ra-r.ra)*.93,M[b].dec-r.dec)*3600
            if q.min()>1: break
            oo=q.idxmin()
        x=N[b][N[b].oid==oo]; T.append((x.night.values,x.c.values))
    if len(T)==len(B): d,mx=drops(T); res.append((r.m,r.sep,len(d),mx,d))
res=pd.DataFrame(res,columns=['g','sep','nd','mx','d']); print('neighbours tested',len(res),'with any drop',(res.nd>0).sum(),'; g<19:',(res.g<19).sum(),'with any',((res.g<19)&(res.nd>0)).sum(),'largest step g<19 %.3f'%res[res.g<19].mx.max()); print(res[res.nd>0].to_string())
