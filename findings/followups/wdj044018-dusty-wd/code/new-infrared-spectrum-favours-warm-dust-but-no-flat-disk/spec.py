"""Mean SPHEREx spectrum: white dwarf, blank places, ordinary stars"""
import pandas as pd,numpy as np
d=pd.read_csv('sphot.csv'); d=d[d.e<.4]
edges=[.74,.95,1.12,1.4,1.65,2.0,2.42,2.8,3.2,3.6,3.85,4.2,4.45,5.05]
def mean(g):
    f,e=g.f.values,g.e.values
    if len(f)<4: return np.nan,np.nan,len(f)
    for _ in range(4):
        w=1/(e**2+1e-4); m=(w*f).sum()/w.sum(); k=abs(f-m)<4*np.sqrt(e**2+1e-4)*max(1,1.48*np.median(abs(f-m)/e))
        if k.all(): break
        f,e=f[k],e[k]
    w=1/e**2; m=(w*f).sum()/w.sum(); s=max(1,np.sqrt((w*(f-m)**2).sum()/(len(f)-1))); return m,w.sum()**-.5*s,len(f)
bl=[b for b in d.who.unique() if b[0]=='b']
rows=[]
for a,b in zip(edges[:-1],edges[1:]):
    q=d[(d.lam>=a)&(d.lam<b)]; m,e,n=mean(q[q.who=='wd']); B=np.array([mean(q[q.who==x])[:2] for x in bl]); B=B[np.isfinite(B[:,0])]; 
    rows.append(dict(lam=(a+b)/2,f=m,e=e,n=n,blank_mean=B[:,0].mean(),blank_sd=B[:,0].std(ddof=1),blank_err=np.median(B[:,1]),**{x:mean(q[q.who==x])[0] for x in d.who.unique() if x[0]=='s'}))
r=pd.DataFrame(rows); r['corr']=r.f-r.blank_mean; r['err']=np.maximum(r.e,r.blank_sd)
P=np.array([[.755,.1497],[.866,.1417],[1.02,.1319],[1.25,.1074],[2.149,.0530],[3.353,.0250],[4.603,.0132]])   # ordinary white dwarfs of this colour, sed.py; below 1 micron Pan-STARRS i and z of the star itself
r['star']=np.exp(np.interp(np.log(r.lam),np.log(P[:,0]),np.log(P[:,1]))); r['rest']=r['corr']-r.star; r['sig']=r.rest/r.err
print(r.round(4).to_string()); r.round(5).to_csv('spec.csv',index=False)
def bb(l,T): return (1/l)**3/(np.exp(14387.8/(l*T))-1)
for T0 in(670,): x=bb(r.lam,T0)/bb(4.603,T0)*.191; print('predicted warm body 670 K',x.round(3).tolist(),'chi2 %.1f'%(((r.rest-x)/r.err)**2).sum(),'; no excess chi2 %.1f'%((r.rest/r.err)**2).sum(),'for',len(r))
best=[]
for T in range(300,1800,10): x=bb(r.lam,T); a=(x*r.rest/r.err**2).sum()/(x*x/r.err**2).sum(); best.append(((((r.rest-a*x)/r.err)**2).sum(),T,a*bb(4.603,T),a*bb(3.353,T)))
c=min(best); ok=[b[1] for b in best if b[0]<c[0]+1]; print('SPHEREx alone: T %d (%d-%d) chi2 %.1f; light at 4.6 %.3f, 3.35 %.3f mJy'%(c[1],min(ok),max(ok),c[0],c[2],c[3]))
for n,(l0,al) in {'power law nu^-2':(4.603,2.),'nu^-1':(4.603,1.)}.items(): x=.191*(r.lam/l0)**al; print(n,'chi2 %.1f'%(((r.rest-x)/r.err)**2).sum())
