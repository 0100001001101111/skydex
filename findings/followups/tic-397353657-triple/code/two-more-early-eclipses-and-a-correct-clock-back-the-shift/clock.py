"""Is the clock of Sector 1751 right? Nine other eclipsing binaries nearby: period from Sector 43/44 to 70/71 (2021 to 2023), then the shift in January 2026"""
from lc import *
from multiprocessing import Pool
E=pd.read_csv('ebs.csv')
def cur(n,s,r):
    d,_=load(f'tc/{n}_{s}.zip',r.ra,r.dec,ap=1.8); d=d[(d.q==0)&(np.abs(d.cx)<8*mad(d.cx))&(np.abs(d.cy)<8*mad(d.cy))]; t,f=d.t.values,d.f.values
    if len(t)>5000: k=len(t)//3*3; t,f=t[:k].reshape(-1,3).mean(1),f[:k].reshape(-1,3).mean(1)     # ten-minute averages like the older sectors
    elif s==1751: b=np.floor((t-t[0])/(600/86400)+.25).astype(int); c=np.bincount(b); t,f=(np.bincount(b,t)/np.maximum(c,1))[c>1],(np.bincount(b,f)/np.maximum(c,1))[c>1]
    return t,f
def design(t,ph,K,P):
    A=[np.cos(2*np.pi*k*ph) for k in range(1,K+1)]+[np.sin(2*np.pi*k*ph) for k in range(1,K+1)]; return np.array(A).T
def slow(t):
    seg=np.cumsum(np.r_[0,np.diff(t)>.15]); A=[]
    for s in np.unique(seg): g=seg==s; x=(t-t[g].mean()); A+=[g*1.,g*x]
    return np.array(A).T
def job(r):
    n=r['name']; r=pd.Series(r); import glob; ss=sorted(int(p.split('_')[-1][:-4]) for p in glob.glob(f'tc/{n}_*.zip')); K=12 if r.type in('EW','EC') else 30; C={s:cur(n,s,r) for s in ss}; mid=ss[1]; t2,f2=C[mid]; P=r.period
    def fitP(P):      # best period with both old sectors in one timetable
        def chi(P):
            q=0
            t=np.r_[C[ss[0]][0],t2]; f=np.r_[C[ss[0]][1],f2]; A=np.c_[design(t,(t/P)%1,K,P),slow(t)]; c,*_=np.linalg.lstsq(A,f,rcond=1e-8); return ((f-A@c)**2).sum()
        for w,m in((P*P/790*1.2,121),(P*P/790*.05,41),(P*P/790*.004,41)):
            g=P+np.linspace(-w,w,m); P=g[np.argmin([chi(p) for p in g])]
        return P
    Pb=fitP(P); A=np.c_[design(t2,(t2/Pb)%1,K,Pb),slow(t2)]; c,*_=np.linalg.lstsq(A,f2,rcond=1e-8); T=c[:2*K]; sr=mad(f2-A@c); out=dict(name=n,type=r.type,period=Pb,template_scatter=sr)
    for s in ss:
        t,f=C[s]; g=np.arange(-60,60.1,.5); ch=[]
        for z in g:
            m=design(t,((t-z/1440)/Pb)%1,K,Pb)@T; B=np.c_[slow(t),m]; q,*_=np.linalg.lstsq(B,f,rcond=1e-8); rr=f-B@q; k=np.abs(rr)<5*mad(rr); ch.append(np.minimum(rr**2,(5*mad(rr))**2).sum() if q[-1]>.3 else np.nan)
        ch=np.array(ch); i=np.nanargmin(ch); s2=ch[i]/(len(t)-10); ok=g[(ch-ch[i])/s2<1]; out[f'shift_{"old mid new".split()[ss.index(s)]}']=g[i]; out[f'err_{"old mid new".split()[ss.index(s)]}']=(ok.max()-ok.min())/2+.25
    return out
if __name__=='__main__':
    with Pool(9) as p: O=pd.DataFrame(p.map(job,E.to_dict('records')))
    print(O.round(4).to_string(index=False)); O.round(5).to_csv('clock.csv',index=False); g=O[O.err_new<4]; print('good ones',len(g),'shift in January 2026: median %+.1f, all %s min'%(g.shift_new.median(),' '.join('%+.1f+-%.1f'%v for v in zip(g.shift_new,g.err_new))))
