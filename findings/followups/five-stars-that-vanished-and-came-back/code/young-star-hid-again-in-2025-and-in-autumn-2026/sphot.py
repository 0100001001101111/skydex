"""SPHEREx: light at the place of the young star and of comparison stars in every exposure. Star shape at the CatWISE places plus a sloping sky, fitted together. The neighbour 4 arcsec west cannot be separated and stays in the light of the star (it is the same at all times)."""
import glob,numpy as np,pandas as pd,warnings,logging
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from multiprocessing import Pool
warnings.filterwarnings('ignore'); logging.disable(50); RA,DEC=296.58119,24.51309; c=np.cos(np.radians(DEC)); PX=(6.15/206265)**2*1e9
W=np.loadtxt('catwise.txt'); W=W[(W[:,4]>4.)&(W[:,2]<15.6)&(W[:,4]<70)]; C=np.vstack([[RA,DEC,14.29,14.18,0.],W]); X=(C[:,0]-RA)*c*3600; Y=(C[:,1]-DEC)*3600
CT=[i for i in range(1,len(C)) if C[i,4]<45 and 13.3<C[i,2]<14.75 and (np.hypot(X-X[i],Y-Y[i])[(C[:,2]<C[i,2]+1.)]<9).sum()==1]
B=sum(1<<b for b in(0,1,2,6,7,9,10,11,14,15,17,19)); 
def shape(p,xx,yy,x,y): return map_coordinates(p,[(yy-y)*5+16,(xx-x)*5+16],order=1,cval=0.)
def run(f):
    try:
        h=fits.open(f,memmap=False); H=h[1].header; im=h[1].data.astype(float); ny,nx=im.shape; w=WCS(H); x,y=w.all_world2pix(C[:,0],C[:,1],0)
        wa=WCS(H,fobj=h,key='W'); wa.sip=None; lam=float(wa.wcs_pix2world([[x[0],y[0]]],0)[0][0]); E=h['EPSF'].data; j=int(np.argmin(np.hypot(E['XCENTER']-(x[0]-(H['CRPIX1A']-1)),E['YCENTER']-(y[0]-(H['CRPIX2A']-1))))); p=E['EPSF'][j].astype(float); p=p/p.sum()*25
    except Exception as e: return [(f,np.nan,np.nan,-9,repr(e)[:80],0)]
    v=h['VARIANCE'].data; bad=~np.isfinite(im)|~(v>0)|((h['FLAGS'].data&B)>0); yy,xx=np.mgrid[:ny,:nx]; R=[]
    for i in [0]+CT:
        u,z=x[i],y[i]
        if not(4<u<nx-5 and 4<z<ny-5): continue
        n=(np.hypot(xx-u,yy-z)<6.5)&~bad; a,b=int(round(z)),int(round(u))
        if n.sum()<80 or bad[a-1:a+2,b-1:b+2].any(): continue
        o=[k for k in range(len(C)) if k!=i and np.hypot(x[k]-u,y[k]-z)<9]; s=np.sqrt(v[n]+(.02*np.clip(im[n]-np.median(im[n]),0,None))**2); A=np.array([shape(p,xx[n],yy[n],u,z)]+[shape(p,xx[n],yy[n],x[k],y[k]) for k in o]+[np.ones(n.sum()),(xx[n]-u)/8,(yy[n]-z)/8]).T/s[:,None]; K=np.linalg.pinv(A.T@A,rcond=1e-9); q=K@(A.T@(im[n]/s)); R.append((f[3:-5],float(H['MJD-AVG']),lam,i,q[0]*PX,K[0,0]**.5*PX))
    return R
if __name__=='__main__':
    with Pool(8) as P: d=pd.DataFrame(sum(P.map(run,sorted(glob.glob('sp/*.fits')),chunksize=4),[]),columns='exp mjd lam i f e'.split())
    print('failed',(d.i==-9).sum(),d[d.i==-9].f.unique()[:3]); d=d[d.i>=0]; d['f']=d.f.astype(float); d.round(4).to_csv('sphot.csv',index=False); print(d.exp.nunique(),'exposures; comparison stars',len(CT),[ (round(C[i,2],1),round(C[i,4])) for i in CT])
