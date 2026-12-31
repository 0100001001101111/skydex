"""Own light curves from TESS images, nine sectors (109-111 not in the entry). In each sector: slow trend (spline with 4-day knots) plus
cos/sin at once, twice and three times the orbital frequency, dates from the Gaia speeds. phase 0 = star moving away fastest."""
import glob,io,zipfile,numpy as np,pandas as pd,re,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ProcessPoolExecutor as PE
O=pd.read_csv('orbit.csv').iloc[0]; P,T0=O.P,O['T0']
def raw(s):
    z=zipfile.ZipFile('tc/s%d.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; F=d['FLUX'].astype(float); t=d['TIME']+2457000; q=d['QUALITY']; w=WCS(h[2].header); x,y=w.all_world2pix([[119.064664,-35.407614]],0)[0]
    ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2)); return t[ok],F[ok],x,y
def lc(s,r=1.6):
    t,F,x,y=raw(s); Y,X=np.indices(F.shape[1:]); D=np.hypot(X-x,Y-y); med=np.median(F,0); bgm=(D>3.5)&(med<np.percentile(med[D>3.5],35)); bg=np.median(F[:,bgm],1); f=(F-bg[:,None,None])[:,D<r].sum(1)
    n=max(1,int(round(1800/(np.median(np.diff(t))*86400)))); m=len(t)//n*n; b=np.array_split(np.arange(m),m//n); T=np.array([t[i].mean() for i in b]); G=np.array([np.median(f[i]) for i in b]); B=np.array([np.median(bg[i]) for i in b]); k=np.array([t[i[-1]]-t[i[0]]<.05 for i in b])
    T,G,B=T[k],G[k],B[k]; g=B<np.median(B)+6*1.4826*np.median(abs(B-np.median(B))); return T[g],G[g]/np.median(G[g])
def basis(T,kn=4.):
    seg=np.r_[0,np.cumsum(np.diff(T)>.5)]; X=[]
    for a in np.unique(seg):
        i=seg==a; u=T[i]; L=np.ptp(u); m=max(2,int(round(L/kn))+3); 
        if i.sum()<30: continue
        z=(u-u[0])/max(L,1e-3); K=np.linspace(0,1,max(2,m-2))
        for c in [np.ones(i.sum()),z,z**2,z**3]+[np.clip(z-k,0,None)**3 for k in K[1:-1]]: v=np.zeros(len(T)); v[i]=c; X.append(v)
    return np.array(X).T
def fit(s,r=1.6,shift=0.,Pp=None):
    T,G=lc(s,r) if not isinstance(s,tuple) else s; p=2*np.pi*(T-T0-shift)/(Pp or P); B=basis(T); H=np.array([f(k*p) for k in (1,2,3) for f in (np.cos,np.sin)]).T; X=np.c_[B,H]; k=np.ones(len(T),bool)&(abs(B).sum(1)>0)
    for _ in range(4): c,*_=np.linalg.lstsq(X[k],G[k],rcond=None); q=G-X@c; sg=1.4826*np.median(abs(q[k])); k=k&(abs(q)<4*sg)
    A=np.linalg.pinv(X[k].T@X[k]); rho=np.corrcoef(q[k][1:],q[k][:-1])[0,1]; return c[-6:]*1e3,np.sqrt(np.diag(A)[-6:])*sg*1e3*np.sqrt((1+max(rho,0))/(1-max(rho,0))),T[k],(G-B@c[:-6])[k],q[k],sg
def one(s):
    try: return s,fit(s),fit(s,1.1)[0],fit(s,2.3)[0]
    except Exception as e: return s,str(e)
if __name__=='__main__':
    with PE(9) as ex: R=list(ex.map(one,[7,8,34,35,61,88,109,110,111]))
    A=[];L=[]
    for r in R:
        if len(r)==2: print(r); continue
        s,(c,e,T,G,q,sg),c1,c2=r; A.append(np.r_[s,c,e]); L.append(pd.DataFrame(dict(s=s,t=T,f=G,r=q))); print('S%-3d n %4d noise %.2f ppt | cos1 %+.2f sin1 %+.2f | cos2 %+.2f sin2 %+.2f | cos3 %+.2f sin3 %+.2f (+-%.2f) | aperture small/large sin1 %+.2f %+.2f cos2 %+.2f %+.2f'%(s,len(T),sg*1e3,*c,e.mean(),c1[1],c2[1],c1[2],c2[2]))
    A=np.array(A); L=pd.concat(L); L.to_csv('lc.csv',index=False); m,s=np.average(A[:,1:7],axis=0,weights=1/A[:,7:]**2),A[:,1:7].std(0,ddof=1)/len(A)**.5; print('mean',m.round(2),'+-',s.round(2)); np.savetxt('harm.txt',np.c_[m,s])
    old=A[:,0]<100
    for nm,k in (('old six',old),('new',~old)): print(nm,A[k,1:7].mean(0).round(2))
