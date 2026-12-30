"""Own light curves, independent of the entry's script: weighted sums of the difference images in several pixel sets, one joint fit of slow changes, sky, image shifts and surrounding pixels, and the dip.
usage: own.py -> own.csv (all sectors, methods, the claimed time and 76 other phases, planted dips)"""
import numpy as np,pandas as pd,glob,sys,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
from dip import *
warnings.filterwarnings('ignore'); RA,DEC,PMRA,PMDEC=128.754674,12.485578,-106.26,-13.61; F0=10**(-.4*(15.598-20.44)); mad=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
def load(s):
    h=fits.open(f'x/t_s{s:03d}.fits'); d=h[1].data; g=(d['QUALITY']==0)&np.isfinite(d['TIME'])&(d['TIME']>0); t=d['TIME'][g]+0.; F=d['FLUX'][g].astype(float); g=np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); t,F=t[g],F[g]; yr=(t.mean()-388.5)/365.25
    x,y=[float(v) for v in WCS(h[2].header).all_world2pix(RA+PMRA*yr/3.6e6/np.cos(np.radians(DEC)),DEC+PMDEC*yr/3.6e6,0)]; return t,F,x,y,np.median(np.diff(t))
def series(s,mode,plant=0.,Tp=0.):
    t,F,x,y,c=load(s); n,ny,nx=F.shape; Y,X=np.mgrid[:ny,:nx]; R=np.hypot(X-x,Y-y); spot=np.exp(-((X-x)**2+(Y-y)**2)/(2*.75**2)); spot/=spot.sum()
    if plant: k=np.round((t-Tp)/P0); F=F-plant*F0*shape(t-Tp-k*P0,c)[:,None,None]*spot
    M=np.median(F,0); D=F-M; ring=(R>3)&(M<np.percentile(M[R>3],55)); sky=np.median(D[:,ring],1); D=D-sky[:,None,None]
    var=np.array([mad(np.diff(D[:,i,j]))**2/2 for i in range(ny) for j in range(nx)]).reshape(ny,nx)
    sel=R<(1.6 if mode!='wide' else 2.3); w=(spot/var)*sel; w/=(w*spot).sum(); f=(D*w).sum((1,2))/F0
    out=(R>3.2)&(R<7.5); A=D[:,out]; A=A/np.maximum(np.std(A,0),1e-9); 
    ok=np.abs(sky-np.median(sky))<10*mad(sky); A=np.clip(A-np.median(A,0),-6,6); U,S,V=np.linalg.svd(A[ok]-A[ok].mean(0),full_matrices=False); k={'pc3':3,'pc8':8,'wide':3,'pc0':0}[mode]; pcs=(A-A[ok].mean(0))@V[:k].T
    gy,gx=np.gradient(M); G=np.stack([(gx*sel).ravel(),(gy*sel).ravel()],1)
    kn=.4; seg=np.cumsum(np.r_[0,np.diff(t)>.3]); B=[]
    for u in np.unique(seg):
        m=seg==u; T=t[m]; K=max(2,int(np.ceil((T[-1]-T[0])/kn))+1) if m.sum()>1 else 1; g=np.linspace(T[0],T[-1]+1e-6,K)
        for i in range(K): b=np.zeros(n); b[m]=np.interp(T,g,np.eye(K)[i]); B.append(b)
    s2=(sky-np.median(sky))/mad(sky); B=np.stack(B+[s2,s2**2]+list((pcs/np.maximum(pcs.std(0),1e-9)).T),1) if k else np.stack(B+[s2,s2**2],1); return t,f,B,ok,c
def fit(t,f,B,ok,c,T,every=1,which=0,P=P0,ret=False):
    n=np.round((t-T)/P); m=shape(t-T-n*P,c); X=[m] if every==1 else [m*((n%2)==0),m*((n%2)==1)]; A=np.column_stack(X+[B]); g=ok.copy()
    for _ in range(5): p,*_r=np.linalg.lstsq(A[g],f[g],rcond=1e-9); r=f-A@p; s=mad(r[g]); g=ok&(np.abs(r)<4*s)
    C=np.linalg.pinv(A[g].T@A[g])*r[g].var(); k=len(X); return [(-p[i],C[i,i]**.5) for i in range(k)]
def job(a):
    s,mode=a; q=series(s,mode); t0=T0-2457000; r=fit(*q,t0)[0]; oe=fit(*q,t0,2); ph=[fit(*q,t0+u*P0)[0][0] for u in np.arange(.12,.89,.02)]
    pl=[]; 
    for u in(.25,.4,.6,.75): z=series(s,mode,.0097,t0+u*P0); pl.append(fit(*z,t0+u*P0)[0][0]-fit(*q,t0+u*P0)[0][0])
    return dict(sector=s,mode=mode,n=len(q[0]),depth=r[0],err=r[1],even=oe[0][0],e_even=oe[0][1],odd=oe[1][0],e_odd=oe[1][1],phase_sd=np.std(ph),phase_max=max(ph),planted_back=np.mean(pl)/.0097)
if __name__=='__main__':
    J=[(s,m) for m in('pc0','pc3','pc8','wide') for s in(72,34,44,45,46,7,1751)]
    with Pool(9) as p: d=pd.DataFrame(p.map(job,J,chunksize=1))
    d.to_csv('own.csv',index=False); print((d.assign(**{k:100*d[k] for k in('depth','err','even','e_even','odd','e_odd','phase_sd','phase_max')})).round(2).to_string())
    for m,q in d.groupby('mode'):
        for nm,k in(('old six',q.sector!=1751),('all seven',q.sector>0)):
            z=q[k]; g=z.planted_back; e=np.maximum(z.err,z.phase_sd)/g; v=z.depth/g; w=1/e**2; oe=[((z[a]/g)*(1/(z['e_'+a]/g)**2)).sum()/(1/(z['e_'+a]/g)**2).sum() for a in('even','odd')]; ee=[(1/(z['e_'+a]/g)**2).sum()**-.5 for a in('even','odd')]; print(m,nm,'depth %.2f+-%.2f %% (%.1f sigma) chi2 %.1f | even %.2f+-%.2f odd %.2f+-%.2f'%(100*(v*w).sum()/w.sum(),100*w.sum()**-.5,(v*w).sum()/w.sum()**.5,(w*(v-(v*w).sum()/w.sum())**2).sum(),100*oe[0],100*ee[0],100*oe[1],100*ee[1]))
