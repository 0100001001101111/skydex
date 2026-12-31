"""Eclipse shape from TESS at full time resolution (Sectors 61-95, 200 s), all lost light in a 3-pixel circle, in units of the star's expected flux.
Model: two equal discs (limb darkening 0.5) crossing; free: size of the discs in days of motion, sky distance at mid-eclipse, light of each star."""
import io,zipfile,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ProcessPoolExecutor as PE
from scipy.optimize import least_squares
from gaia_ecl import times,V
Tm=15.790-.00522555*1.417**3+.0891337*1.417**2-.633923*1.417+.0324473; REF=10**(-.4*(Tm-20.44))
O=pd.read_csv('ent/eclipse_times.csv')
def one(a):
    s,r=a; z=zipfile.ZipFile('tc/s%d.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; F=d['FLUX'].astype(float); t=np.array(d['TIME'],float); x,y=WCS(h[2].header).all_world2pix([[121.042507,-59.417229]],0)[0]; ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]; Y,X=np.indices(F.shape[1:]); D=np.hypot(X-x,Y-y); med=np.median(F,0); bm=(D>3.5)&(med<np.percentile(med[D>3.5],40)); bg=np.median(F[:,bm],1); W=(D<r); G=(F-bg[:,None,None])[:,W].sum(1); o=[]
    for q in O[O.tess_sector==s].itertuples():
        k=(abs(t-q.time_btjd)<.35); u=t[k]-q.model_time_btjd; g=G[k]; c=abs(u)>.075
        if c.sum()<60 or (abs(u)<.04).sum()<20: continue
        p=np.polyfit(u[c],g[c],1); v=(g-np.polyval(p,u))/REF; n=1.4826*np.median(abs(v[c])); o.append(np.c_[u,v,np.full(len(u),n),np.full(len(u),0 if q.eclipse=='A' else 1),np.full(len(u),s)])
    return np.vstack(o) if o else np.zeros((0,5))
g=np.linspace(-1,1,61); GX,GY=np.meshgrid(g,g); RR=GX**2+GY**2; I=np.where(RR<=1,1-.5*(1-np.sqrt(np.clip(1-RR,0,1))),0); I/=I.sum(); dd=np.linspace(0,2.05,120); OV=np.array([I[(GX-a)**2+GY**2<=1].sum() for a in dd]); ov=lambda d:np.interp(d,dd,OV,right=0)
def model(p,u,w): r=p[0]*(1+np.where(w==0,1,-1)*0); b=np.where(w==0,p[1],p[2]); L=np.where(w==0,p[3],p[4]); return -L*ov(np.sqrt(b**2+(u/r)**2))
def fit(A,fix=None,x0=(.035,.8,.8,.08,.08)):
    if fix is None: fr=lambda p:p; lo,hi=[.015,0,0,.01,.01],[.08,2,2,.6,.6]
    f=lambda p:(A[:,1]-model(p,A[:,0],A[:,3]))/A[:,2]; best=None
    for b in (.1,.7,1.3): 
        q=np.array(x0,float); q[1]=q[2]=b; q[3]=q[4]=.05 if b<.5 else .08 if b<1 else .25
        if fix: l,h=fix; q=np.clip(q,np.array(l)+1e-6,np.array(h)-1e-6)
        else: l,h=lo,hi
        o=least_squares(f,q,bounds=(l,h),x_scale=[.01,.3,.3,.05,.05]); best=o if best is None or o.cost<best.cost else best
    return best
if __name__=='__main__':
    print('expected TESS magnitude %.2f'%Tm); S=(61,62,63,64,88,89,90,95)
    for r in (1.5,2.2,3.):
        with PE(8) as ex: A=np.vstack(list(ex.map(one,[(s,r) for s in S]))); 
        k=abs(A[:,0])<.3; A=A[k]; m=abs(A[:,0])<.008
        print('aperture %.1f px: loss at the middle A %.4f B %.4f +- %.4f'%(r,*[np.average(A[m&(A[:,3]==i),1],weights=1/A[m&(A[:,3]==i),2]**2) for i in (0,1)],(1/A[m&(A[:,3]==0),2]**2).sum()**-.5))
        if r==2.2: np.save('A.npy',A); 
    A=np.load('A.npy'); o=fit(A); print('free fit: disc radius %.4f d, distance at middle A %.2f B %.2f radii, light per star A %.3f B %.3f; chi2 %.1f for %d'%(*o.x,2*o.cost,len(A)))
    for i,n in enumerate('AB'):
        q=A[A[:,3]==i]; b=np.arange(-.1,.101,.01); v=[np.average(q[(q[:,0]>=u)&(q[:,0]<u+.01),1],weights=1/q[(q[:,0]>=u)&(q[:,0]<u+.01),2]**2) for u in b[:-1]]; print(n,np.round(np.array(v)*100,1)); pd.DataFrame(dict(x=((b[:-1]+.005)*24).round(3),y=(np.array(v)*100).round(3))).to_csv('p_%s.csv'%n,index=False)
    np.save('free.npy',np.r_[o.x,2*o.cost])
