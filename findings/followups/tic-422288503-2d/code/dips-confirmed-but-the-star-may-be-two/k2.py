"""Own light curve of the red dwarf from the K2 images: plain pixel sums, telescope drift removed with the bright neighbour's position, slow changes with a spline."""
import numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
P,T0=2.427677,2458218.2015-2454833
h=fits.open('tc/k2.fits.gz'); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); q=d['QUALITY']; F0=F.copy()
bad=(q&(1|2|4|8|16|32|64|128|256|2048|4096|32768|65536|1048576))>0; k=np.isfinite(t)&~bad&(np.nansum(F,axis=(1,2))>0); t,F=t[k],F[k]
yy,xx=np.mgrid[:9,:11]; B=(slice(None),slice(3,6),slice(3,9)); s=np.nansum(F[B],axis=(1,2)); cx=np.nansum(F[B]*xx[3:6,3:9],axis=(1,2))/s; cy=np.nansum(F[B]*yy[3:6,3:9],axis=(1,2))/s
AP={'main':[(0,1),(0,2),(0,3),(1,1),(1,2),(1,3)],'small':[(0,2),(1,2),(1,3)],'wide':[(0,1),(0,2),(0,3),(0,4),(1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3)]}
BRIGHT=[(4,5),(4,6),(3,5),(3,6),(5,5),(5,6)]
def bins(x,n): e=np.quantile(x,np.linspace(0,1,n+1)); return e
def clean(f,mask=None,dt=1.0,deg=3,ret=False):
    """linear model fitted at once: cubic-spline-like slow curve (knots every dt days) + drift terms (separately in 6 parts of the campaign)"""
    x=(t-t[0]); kn=np.arange(0,x[-1]+dt,dt); a=np.clip(1-abs(x[:,None]-kn[None])/dt,0,None); u=(cx-np.median(cx))/np.std(cx); v=(cy-np.median(cy))/np.std(cy); part=np.minimum((x/x[-1]*6).astype(int),5); C=[a]
    for p in range(6): z=(part==p)[:,None]; C.append(np.c_[u,v,u*u,u*v,v*v,u**3,v**3]*z)
    A=np.hstack(C); w=np.ones(len(f),bool) if mask is None else ~mask; g=w&np.isfinite(f)&(np.hypot(u,v)<5)
    for _ in range(8):
        S=A[g]; b=np.linalg.solve(S.T@S+1e-6*np.eye(A.shape[1])*len(f),S.T@f[g]); r=f-A@b; sd=1.4826*np.median(abs(r[g]-np.median(r[g]))); g=w&(abs(r)<4.5*sd)&(np.hypot(u,v)<5)
    r[np.hypot(u,v)>=5]=np.nan; return r,sd
def lc(ap,**k): return np.nansum([F[:,a,b] for a,b in ap],axis=0)
def intr(P=P,T0=T0,dur=1.31/24): return abs(((t-T0+P/2)%P)-P/2)<dur/2+.012
def depth(r,sd,P=P,T0=T0,W=.045): ph=((t-T0+P/2)%P)-P/2; g=np.isfinite(r)&(abs(r)<6*sd); i=g&(abs(ph)<W/2); o=g&(abs(ph)>.05)&(abs(ph)<.2); return np.mean(r[o])-np.mean(r[i]),np.std(r[o])/np.sqrt(i.sum()),i.sum()
if __name__=='__main__':
    print(len(t),'images; bright star moves x %.2f y %.2f px rms'%(cx.std(),cy.std()))
    for n,ap in AP.items():
        f=lc(ap); r,sd=clean(f,intr()); D,e,m=depth(r,sd); print('aperture',n,'light %.0f e/s'%np.median(f),'scatter %.2f'%sd,'dip %.2f +- %.2f e/s = %.3f +- %.3f%% (%d images)'%(D,e,100*D/np.median(f),100*e/np.median(f),m))
    f=lc(BRIGHT); r,sd=clean(f,intr()); D,e,m=depth(r,sd); print('bright pair: light %.0f scatter %.1f dip %.1f +- %.1f'%(np.median(f),sd,D,e))
    f=lc(AP['main']); r,sd=clean(f); np.savetxt('k2lc.csv',np.c_[t,r/np.median(f)],delimiter=',',fmt='%.6f',header='t,f',comments='')
    print('dip map, e/s (error)'); 
    for a in range(0,7): print(' '.join('%6.1f(%3.1f)'%depth(*clean(F[:,a,b],intr()))[:2] if np.isfinite(np.nanmedian(F[:,a,b])) and np.isfinite(F[:,a,b]).mean()>.9 else '     nan    ' for b in range(0,9)))
