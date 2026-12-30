"""ZTF r images: the star, its Gaia neighbours and field stars are fitted together at their Gaia places with the star shape of each image. usage: zphot.py -> zphot.csv"""
import glob,numpy as np,pandas as pd,warnings,sys
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from multiprocessing import Pool
warnings.filterwarnings('ignore'); P={l.split()[0]:[float(v) for v in l.split()[1:]] for l in open('stars.txt')}
N={n:pd.read_csv(f'near_{n}.csv').fillna({'pmra':0,'pmdec':0,'bp_rp':1.5}).reset_index(drop=True) for n in P}
def moff(dx,dy,w): return (1+(dx*dx+dy*dy)/w[0]**2)**-w[1]
def targets(n):
    A=N[n]; c=np.cos(np.radians(P[n][1])); X=((A.ra-P[n][0])*c*3600).values; Y=((A.dec-P[n][1])*3600).values; near=[(np.hypot(X-X[i],Y-Y[i])<5).sum()-1 for i in range(len(A))]; me=A.sep.values.argmin(); g=A.g.values
    cal=[i for i in range(len(A)) if 14.5<g[i]<17.6 and A.sep[i]<112 and (g[np.hypot(X-X[i],Y-Y[i])<6]<g[i]+3).sum()==1]
    ctl=[i for i in range(len(A)) if i!=me and abs(g[i]-g[me])<.6 and A.sep[i]<108 and abs(A.bp_rp[i]-A.bp_rp[me])<1.3]; ctl=sorted(ctl,key=lambda i:A.sep[i])[:25]; return me,cal,ctl
TT={n:targets(n) for n in P}
def one(f):
    n=f.split('/')[-1].split('_')[0]; A=N[n]; me,cal,ctl=TT[n]; h=fits.open(f)[0]; H=h.header; a=h.data.astype(float); ny,nx=a.shape; t=H['OBSMJD']; y=(t-51544.5)/365.25-17.5
    try: x,z=WCS(H).all_world2pix(A.ra+A.pmra*y/3.6e6/np.cos(np.radians(P[n][1])),A.dec+A.pmdec*y/3.6e6,0)
    except Exception: return []
    gain=H.get('GAIN',6.2); g=A.g.values
    def patch(i,R,dx,dy,w,fit=False):
        u,v=x[i]+dx,z[i]+dy; i0,j0=int(round(v)),int(round(u)); 
        if not(R+1<j0<nx-R-2 and R+1<i0<ny-R-2): return None
        s=a[i0-R:i0+R+1,j0-R:j0+R+1]; yy,xx=np.mgrid[i0-R:i0+R+1,j0-R:j0+R+1]; m=(np.hypot(xx-u,yy-v)<R+.3)&np.isfinite(s)
        if m.sum()<.9*np.pi*R*R or not np.isfinite(s[R-2:R+3,R-2:R+3]).all(): return None
        o=[k for k in np.flatnonzero(np.hypot(x+dx-u,z+dy-v)<R+4) if k!=i and g[k]<g[i]+(4 if fit else 2.5)]; B=np.column_stack([moff(xx[m]-u,yy[m]-v,w)]+[moff(xx[m]-x[k]-dx,yy[m]-z[k]-dy,w) for k in o]+[np.ones(m.sum())]); return s[m],B
    br=[i for i in cal if g[i]<16.8][:12] or cal[:8]; dx=dy=0.; w=np.array([H.get('SEEING',2.)/1.01/2/(2**(1/3)-1)**.5,3.]).clip([.7,1.7],[7,8])
    def res(p):
        r=[]
        for i in br:
            q=patch(i,8,p[0],p[1],(abs(p[2]),max(1.6,p[3])),True)
            if q is None: continue
            c=np.linalg.lstsq(q[1],q[0],rcond=None)[0]; r.append((q[0]-q[1]@c)/(np.percentile(q[0],99)-np.median(q[0]))*30)
        k=np.concatenate(r) if r else np.zeros(1); out=np.zeros(300*len(br)); out[:len(k)]=k; return out
    s=least_squares(res,[0,0,*w],loss='soft_l1',bounds=([-2,-2,.6,1.6],[2,2,8,9]),x_scale=[.2,.2,.3,.5],max_nfev=25).x; dx,dy,w=s[0],s[1],(abs(s[2]),max(1.6,s[3])); sky=np.nanmedian(a); sd=1.4826*np.nanmedian(np.abs(a-sky)); vol=np.pi*w[0]**2/(w[1]-1); R=[]
    for kind,L in(('star',[me]),('cal',cal),('ctl',ctl)):
        for i in L:
            q=patch(i,7,dx,dy,w)
            if q is None: continue
            D,B=q; var=sd**2; C=np.linalg.pinv(B.T@B); c=C@(B.T@D); k=np.abs(D-B@c)<6*max(sd,(np.abs(c[0])/gain)**.5); C=np.linalg.pinv(B[k].T@B[k]); c=C@(B[k].T@D[k]); R.append((n,f.split('_')[2],t,kind,A.source_id[i],g[i],c[0]*vol,(C[0,0]*var)**.5*vol,2*w[0]*(2**(1/w[1])-1)**.5,H['MAGZP']))
    return R
if __name__=='__main__':
    F=sorted(glob.glob('im/*sciimg.fits'))
    with Pool(8) as p: d=pd.DataFrame(sum(p.map(one,F,chunksize=4),[]),columns='star file mjd kind sid g f e fwhm zp'.split())
    d.to_csv('zphot.csv',index=False); print(len(F),'images',d.groupby('star').file.nunique().to_dict())
