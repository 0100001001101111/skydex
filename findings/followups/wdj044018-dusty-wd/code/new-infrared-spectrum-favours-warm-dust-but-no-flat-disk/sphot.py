"""SPHEREx light at the white dwarf, at stars of similar brightness and at blank places. Star shape at the CatWISE positions plus a sloping sky, fitted together."""
import glob,numpy as np,pandas as pd,warnings,logging
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from multiprocessing import Pool
warnings.filterwarnings('ignore'); logging.disable(50); RA,DEC=70.076173,-7.749252; c=np.cos(np.radians(DEC)); PX=(6.15/206265)**2*1e9
D=pd.read_csv('catwise.csv'); D=D[(D.w1mpro<17.7)&(D.sep>3)]; S=D[['ra','dec','w1mpro','w2mpro']].values; rng=np.random.default_rng(5)
X=(S[:,0]-RA)*c*3600; Y=(S[:,1]-DEC)*3600; near=lambda x,y,q=None:np.sort(np.hypot(X-x,Y-y))
blank=[]
while len(blank)<14:
    x,y=rng.uniform(-75,75,2); d=np.hypot(X-x,Y-y)
    if d.min()>12.5 and d[S[:,2]<15].min()>19.5 and np.hypot(x,y)>25 and all(np.hypot(x-a,y-b)>14 for a,b in blank): blank.append((x,y))
stars=[k for k in range(len(S)) if 15.2<S[k,2]<17.2 and np.hypot(X[k],Y[k])<92 and near(X[k],Y[k])[1]>9]
TG=[('wd',0,0)]+[(f's{k}',X[k],Y[k]) for k in stars]+[(f'b{k}',*b) for k,b in enumerate(blank)]
B=sum(1<<b for b in(0,1,2,6,7,9,10,11,14,15,17,19))
def shape(p,xx,yy,x,y): return map_coordinates(p,[(yy-y)*5+16,(xx-x)*5+16],order=1,cval=0.)
def run(f):
    try:
        h=fits.open(f,memmap=False); H=h[1].header; im=h[1].data.astype(float); ny,nx=im.shape; w=WCS(H); to=lambda x,y:w.all_world2pix(RA+np.asarray(x)/3600/c,DEC+np.asarray(y)/3600,0)
        x0,y0=[float(v) for v in to(0.,0.)]; wa=WCS(H,fobj=h,key='W'); wa.sip=None; g=[float(v[0]) for v in wa.wcs_pix2world([[x0,y0]],0).T]; lam=g[0]; E=h['EPSF'].data; j=int(np.argmin(np.hypot(E['XCENTER']-(x0-(H['CRPIX1A']-1)),E['YCENTER']-(y0-(H['CRPIX2A']-1))))); p=E['EPSF'][j].astype(float); p=p/p.sum()*25
    except Exception as e: return [(f,np.nan,np.nan,'fail',repr(e)[:80],0)]
    v=h['VARIANCE'].data; bad=~np.isfinite(im)|~(v>0)|((h['FLAGS'].data&B)>0); yy,xx=np.mgrid[:ny,:nx]; sx,sy=to(X,Y); R=[]
    for n_,tx,ty in TG:
        u,z=[float(q) for q in to(tx,ty)]
        if not(4<u<nx-5 and 4<z<ny-5): continue
        n=(np.hypot(xx-u,yy-z)<5.5)&~bad; a,b=int(round(z)),int(round(u))
        if n.sum()<55 or bad[a-1:a+2,b-1:b+2].any(): continue
        o=[k for k in range(len(S)) if .5<np.hypot(sx[k]-u,sy[k]-z)<8]; s=np.sqrt(v[n]+(.02*np.clip(im[n]-np.median(im[n]),0,None))**2)
        A=np.array([shape(p,xx[n],yy[n],u,z)]+[shape(p,xx[n],yy[n],sx[k],sy[k]) for k in o]+[np.ones(n.sum()),(xx[n]-u)/8,(yy[n]-z)/8]).T/s[:,None]; K=np.linalg.pinv(A.T@A,rcond=1e-9); q=K@(A.T@(im[n]/s)); r=(im[n]/s-A@q); R.append((f[3:-5],float(H['MJD-AVG']),lam,n_,q[0]*PX,K[0,0]**.5*PX*max(1,np.sqrt((r**2).sum()/max(1,n.sum()-len(q))))))
    return R
if __name__=='__main__':
    print('stars',[(a,[round(float(m),2) for m in S[int(a[1:]),2:4]]) for a,_,_ in TG if a[0]=='s'],'blank',len(blank))
    with Pool(8) as P: d=pd.DataFrame(sum(P.map(run,sorted(glob.glob('sp/*.fits')),chunksize=4),[]),columns='exp mjd lam who f e'.split())
    print('failed',(d.who=='fail').sum(),d[d.who=='fail'].f.unique()[:3]); d=d[d.who!='fail']; d['f']=d.f.astype(float); d.round(5).to_csv('sphot.csv',index=False); print(d.exp.nunique(),'exposures')
