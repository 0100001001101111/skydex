# strength of the double wave in each colour: our star against bulge giants of the same kind. A hot companion weakens the wave in blue light
import csv,os,json,numpy as np
from multiprocessing import Pool
S='4094164247651404928'
def gaia(f):
    R=list(csv.DictReader(open(f))); g=lambda k:np.array([float(r[k]) if r[k] not in('','null','NaN','nan') else np.nan for r in R]); O={}
    for b in('g','bp','rp'):
        t,m,e=g(b+'_obs_time'),g(b+'_mag'),1.086*g(b+'_flux_error')/g(b+'_flux'); k=np.isfinite(t+m+e)&(abs(m-np.nanmedian(m))<.6); O[b]=(t[k]-1802.5,m[k],0*t[k])
    return O
def ztf(f,maxn=2000):
    O={}
    R=[r for r in csv.DictReader(open(f)) if r['catflags']=='0']
    for b in('zg','zr'):
        D={}
        for r in R:
            if r['filtercode']==b: D.setdefault((r['oid']),[]).append((float(r['mjd'])-56999.5,float(r['mag']),float(r['magerr'])))
        D=[np.array(v) for v in D.values() if len(v)>=25]
        Z=[]
        for i,d in enumerate(D):  # nightly medians, each ZTF field on its own zero
            d[:,1]-=np.median(d[:,1]); d=d[(abs(d[:,1])<.6)&(d[:,2]<.06)]; n=np.floor(d[:,0]); Z+=[(d[n==q,0].mean(),np.median(d[n==q,1]),i) for q in np.unique(n)]
        if len(Z)>40: O[b]=tuple(np.array(sorted(Z)).T)
    return O
def A(t,P): w=2*np.pi*t/P; return np.c_[np.ones(len(t)),np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w)]
def rob(X,m,n=8):  # robust linear fit, scatter, errors
    u=np.ones(len(m))
    for _ in range(n): p=np.linalg.lstsq(X*u[:,None],m*u,rcond=None)[0]; r=m-X@p; s=max(1.4826*np.median(abs(r))*np.sqrt(len(m)/max(len(m)-X.shape[1],1)),.002); u=1/np.sqrt(1+(r/3/s)**2)
    return p,s,np.linalg.inv((X*u[:,None]).T@(X*u[:,None]))*s*s*1.1,r
def off(L):  # one zero point for every field
    f=L[2]; return np.array([f==q for q in np.unique(f)]).T*1.
def fit(L,P0,w=.004,n=161):
    """L: band -> (time, mag, field). Common period from all bands together, then the double wave in each band along one common phase"""
    L={b:v for b,v in L.items() if len(v[0])>=14}; s={b:rob(np.c_[A(v[0],P0)[:,1:],off(v)],v[1])[1] for b,v in L.items()}; best=None
    for it in range(2):
        for P in (P0 if it==0 else best[1])*(1+np.linspace(-w,w,n)/(1 if it==0 else 20)):
            c=0;C={}
            for b,(t,m,f) in L.items(): p,_,_,r=rob(np.c_[A(t,P)[:,1:],off(L[b])],m,3); c+=np.log1p((r/2/s[b])**2).sum(); C[b]=p
            if best is None or c<best[0]: best=(c,P,C)
    P=best[1]; z=sum((p[2]+1j*p[3])/s[b]**2*len(L[b][0]) for b,p in best[2].items()); ph=np.angle(z); O={'P':P}
    for b,(t,m,f) in L.items():
        w2=4*np.pi*t/P-ph; v=2*np.pi*t/P; p,sc,C,r=rob(np.c_[np.cos(w2),np.sin(w2),np.cos(v),np.sin(v),off(L[b])],m); O[b]=(p[0],C[0,0]**.5,sc,len(t))
    return O
def ratio(o,a,b): r=o[a][0]/o[b][0]; return r,abs(r)*np.hypot(o[a][1]/o[a][0],o[b][1]/o[b][0])
def one(r):
    o=dict(name=r['name'],id=r['id'],P=float(r['P']),g=float(r['g']),bp=float(r['bp'] or 0),col=float(r['bp'] or 0)-float(r['rp'] or 0),amp=float(r['amp']))
    for pre,load,f,a,b,k in(('',gaia,f"gp/{r['id']}.csv",'bp','rp','a'),('z',ztf,f"zt/{r['id']}.csv",'zg','zr','za')):
        if os.path.exists(f):
            try: q=fit(load(f),o['P']); o[pre+'r'],o[('e' if not pre else 'ze')+'r']=ratio(q,a,b); o[k]=q[b][0]; o[k+'P']=q['P']
            except Exception as x: o['x'+pre]=repr(x)[:80]
    return o
if __name__=='__main__':
    T=fit(gaia('ep/EPOCH_PHOTOMETRY.'+S),52.06); Z=fit(ztf('zt/target.csv'),52.06)
    print('our star',{k:(np.round(v,4) if k!='P' else v) for k,v in T.items()}); print('  ZTF',{k:np.round(v,4) for k,v in Z.items()}); print('  BP/RP %.3f+-%.3f'%ratio(T,'bp','rp'),' g/r %.3f+-%.3f'%ratio(Z,'zg','zr'))
    with Pool(9) as p: R=p.map(one,list(csv.DictReader(open('controls.csv'))))
    json.dump(R,open('waves.json','w'))
    for k,e,a,v,lab in(('r','er','a',ratio(T,'bp','rp'),'Gaia BP/RP'),('zr','zer','za',ratio(Z,'zg','zr'),'ZTF g/r')):
        G=[o for o in R if k in o and np.isfinite(o[k]) and o[e]<.12 and o[a]>.04]; x=np.array([o[k] for o in G]); er=np.array([o[e] for o in G])
        if len(x)<5: print(lab,len(x)); continue
        m=np.median(x); print(lab,'good controls',len(x),'of',sum(k in o for o in R),'median %.3f scatter %.3f (median error %.3f), 5-95%% %.2f-%.2f; at or below our %.3f: %d'%(m,1.4826*np.median(abs(x-m)),np.median(er),*np.percentile(x,[5,95]),v[0],(x<=v[0]).sum()))
