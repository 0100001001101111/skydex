"""Own light curves of EPIC 212675239 from the K2 images: plain pixel sums, telescope drift removed with the star's own position along the roll direction, slow changes in the same fit. No published light curve is used."""
import numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
P0,T0=.2928272,2457749.0016-2454833
def read(c):
    d=fits.open('tpf/c%02d.fits.gz'%c)[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); q=d['QUALITY']; B=(1|2|4|8|16|32|64|128|256|2048|4096|32768|65536|1048576); k=np.isfinite(t)&((q&B)==0)&(np.nansum(F,(1,2))>0); t,F=t[k],np.nan_to_num(F[k]); m=np.median(F,0); a=np.unravel_index(m.argmax(),m.shape); yy,xx=np.mgrid[:m.shape[0],:m.shape[1]]; r=np.hypot(xx-a[1],yy-a[0]); sky=np.median(F[:,(r>3)&(m<np.percentile(m[m!=0],45))],1); F=F-sky[:,None,None]*(m!=0); w=r<2.6; s=F[:,w].sum(1); cx=(F[:,w]*xx[w]).sum(1)/s; cy=(F[:,w]*yy[w]).sum(1)/s; return t,F,m,cx,cy
def aps(m): return {'small':m>.12*m.max(),'main':m>.02*m.max(),'wide':m>.006*m.max()}
def clean(t,f,cx,cy,dt=.75,mask=None,parts=8,nk=9):
    """one linear fit: slow curve (knots every dt days) and a curve in roll position with nk knots in each of `parts` time blocks"""
    ok=np.ones(len(t),bool) if mask is None else ~mask; x=t-t[0]; dx=np.c_[cx-np.median(cx),cy-np.median(cy)]; g=np.hypot(*(dx/np.std(dx,0)).T)<5; u=np.linalg.svd(dx[g],full_matrices=False)[2]; a,b=(dx@u.T).T; kn=np.arange(0,x[-1]+dt,dt); C=[np.clip(1-abs(x[:,None]-kn[None])/dt,0,None)]; p=np.minimum((x/x[-1]*parts).astype(int),parts-1)
    for i in range(parts):
        z=p==i; q=np.unique(np.quantile(a[z&g],np.linspace(0,1,nk))); H=np.array([np.interp(a,q,np.eye(len(q))[j]) for j in range(1,len(q))]).T; C.append(np.c_[H,b,b*b,a*b]*z[:,None])
    A=np.hstack(C); s=np.r_[1,1] ; A=A/np.maximum(np.std(A,0),1e-9); y=f/np.median(f)-1; k=ok&g
    for _ in range(8): S=A[k]; c=np.linalg.solve(S.T@S+1e-5*len(y)*np.eye(A.shape[1]),S.T@y[k]); r=y-A@c; sd=1.4826*np.median(abs(r[k]-np.median(r[k]))); k=ok&g&(abs(r)<4*sd)
    v=g&(r<4*sd)&(r>-5*sd); return r,sd,v
def ph(t,P=P0,T=T0): return ((t-T+P/2)%P)-P/2
def dip(t,r,v,P=P0,T=T0,W=.7/24,sd=None):
    x=ph(t,P,T); i=v&(abs(x)<W/2); o=v&(abs(x)>W/2+.0204)&(abs(x)<.146); sd=np.std(r[o]) if sd is None else sd; return 1e6*(r[o].mean()-r[i].mean()),1e6*sd*np.sqrt(1/i.sum()+1/o.sum())
if __name__=='__main__':
    for c in(6,17):
        t,F,m,cx,cy=read(c); print('campaign',c,len(t),'images; position moves %.2f %.2f px'%(np.std(cx),np.std(cy)))
        for n,a in aps(m).items():
            f=F[:,a].sum(1); r,sd,v=clean(t,f,cx,cy); r2,_,v2=clean(t,f,cx,cy,mask=abs(ph(t))<.6/24); print('  %-5s %2d px light %.0f, scatter %.0f ppm; dip %.0f +- %.0f ppm; dips left out of the cleaning %.0f +- %.0f'%(n,a.sum(),np.median(f),1e6*sd,*dip(t,r,v),*dip(t,r2,v2)))
        f=F[:,aps(m)['main']].sum(1); print('   other settings:',[(dt,pt,nk,'%.0f +- %.0f'%dip(t,*clean(t,f,cx,cy,dt=dt,parts=pt,nk=nk)[::2])) for dt,pt,nk in((.5,8,9),(1.2,8,9),(.75,5,9),(.75,12,7),(.75,8,15))])
