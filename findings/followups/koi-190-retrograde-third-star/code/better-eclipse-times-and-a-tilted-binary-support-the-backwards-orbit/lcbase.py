"""Own light curves from the raw TESS images (not the entry's), and the time of every eclipse, also those only partly covered"""
import numpy as np,pandas as pd,zipfile,io,warnings,sys
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
T0,H=2474.73,2.76407272/2; mad=lambda a:1.4826*np.nanmedian(np.abs(a-np.nanmedian(a)))
def load(p,ra,de,pma=0,pmd=0,ap=2.6):
    Z=zipfile.ZipFile(p); n=[a for a in Z.namelist() if a.endswith('.fits')][0]; h=fits.open(io.BytesIO(Z.read(n))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); q=d['QUALITY'].astype(int); yr=(np.nanmedian(t)-388.5)/365.25
    x,y=[float(v) for v in WCS(h[2].header).all_world2pix(ra+pma*yr/3.6e6/np.cos(np.radians(de)),de+pmd*yr/3.6e6,0)]; ok=np.isfinite(t)&(t>0)&np.isfinite(F).all((1,2)); t,F,q=t[ok],F[ok],q[ok]; s=np.abs(F).sum((1,2))>0; t,F,q=t[s],F[s],q[s]
    Y,X=np.mgrid[:F.shape[1],:F.shape[2]]; R=np.hypot(X-x,Y-y); M=np.median(F[q==0],0); dk=(R>4)&(M<np.percentile(M[R>4],35)); sky=np.median(F[:,dk],1); G=F-sky[:,None,None]; w=R<ap; f=G[:,w].sum(1); cx=(G[:,w]*X[w]).sum(1)/f; cy=(G[:,w]*Y[w]).sum(1)/f; m=np.median(f[q==0]); return pd.DataFrame(dict(t=t,f=f/m,q=q,sky=sky/m,cx=cx-np.median(cx),cy=cy-np.median(cy))),dict(x=x,y=y,flux=m)
def shape(x,sig,c,k=2.): return np.mean([np.exp(-.5*np.abs((x+o*c)/sig)**k) for o in np.linspace(-.45,.45,7)],0)     # x, sig, c in minutes
def dip(d,c0,sig=20.9,depth=None,half=.32,grid=np.arange(-75,75.1,.5),deg=2,helpers=True):
    """time of the dip near c0: returns shift, error, depth, error, points near the middle"""
    g=d[np.abs(d.t-c0)<half]; 
    if len(g)<25: return None
    m=(g.t.values-c0)*1440; c=np.median(np.diff(g.t))*1440; A=[np.ones(len(g))]+[(m/300)**i for i in range(1,deg+1)]
    if helpers: A+=[(g[v]-g[v].median()).values/max(mad(g[v]),1e-9) for v in('sky','cx','cy')]
    A=np.array(A).T; y=g.f.values; R=[]
    for z in grid:
        s=-shape(m-z,sig,c); B=np.c_[A,s] if depth is None else A; yy=y if depth is None else y-depth*s; p,*_=np.linalg.lstsq(B,yy,rcond=None); r=yy-B@p; R.append(((r**2).sum(),p[-1] if depth is None else depth))
    R=np.array(R); 
    if depth is None: R[R[:,1]<=0,0]=R[:,0].max()
    i=R[:,0].argmin(); sd2=R[i,0]/max(1,len(g)-A.shape[1]-2); ch=(R[:,0]-R[i,0])/sd2; ok=grid[ch<1]; return grid[i],(ok.max()-ok.min())/2+.25,R[i,1],sd2**.5,ch
if __name__=='__main__':
    S=dict(ra=70.7945458817766,de=17.9888419866493,pma=3.,pmd=-98.9)
    for s in(43,44,70,71,1751):
        d,i=load(f'tc/T_{s}.zip',**S); d.to_csv(f'lc_{s}.csv',index=False); print(s,len(d),'good %d'%(d.q==0).sum(),'cadence %.0f s'%(np.median(np.diff(d.t))*86400),'%.3f-%.3f'%(d.t.min(),d.t.max()),{k:round(v,2) for k,v in i.items()},'gaps over 1 h:',[(round(a,2),round(b,2)) for a,b in zip(d.t[:-1],d.t[1:]) if b-a>.042])
    d=pd.read_csv('lc_1751.csv')
    for n in range(1142,1152):
        c=T0+n*H; g=d[np.abs(d.t-c)<.16]; print(n,'sec' if n%2 else 'pri','%.3f'%c,len(g),'good',(g.q==0).sum(),'quality',dict(g.q[g.q>0].value_counts()),'range %+.0f..%+.0f min'%(((g.t-c).min()*1440,(g.t-c).max()*1440) if len(g) else (0,0)))
