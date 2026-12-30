"""DECam: brightness of the star on the Pan-STARRS scale in every exposure, with a colour term from the comparison stars; the same for each comparison star left out -> dphot.csv"""
import glob,sys,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.filterwarnings('ignore'); S=3562532882197308288; N=pd.read_csv('near.csv'); P=pd.read_csv('ps1.csv'); P=P.sort_values('nDetections',ascending=False).reset_index(drop=True)
c=np.cos(np.radians(-15.8)); ix=[]; 
for r in N.itertuples():
    ra=r.ra+(r.pmra if r.pmra==r.pmra else 0)*-5.5/3.6e6/c; de=r.dec+(r.pmdec if r.pmdec==r.pmdec else 0)*-5.5/3.6e6   # Gaia epoch 2017.5 -> 2012
    k=np.hypot((P.raMean-ra)*c,P.decMean-de)*3600; j=k.idxmin(); ix.append(j if k[j]<.7 else -1)
for b in 'griz': N[b]=[P.loc[j,b+'MeanPSFMag'] if j>=0 and 0<P.loc[j,b+'MeanPSFMag']<25 else np.nan for j in ix]
N['iso']=[((np.hypot((N.ra-r.ra)*c,N.dec-r.dec)*3600<6)&(N.g<r.g+3)).sum()==1 for r in N.itertuples()]
G=pd.read_csv('near.csv').g; N['G']=G
AP=(1.2,1.6,2.2)
def ap(a,x,y,r,b): i,j=np.indices(a.shape); return (np.clip(r+.5-np.hypot(j-x,i-y),0,1)*(a-b)).sum()
def one(f):
    H=fits.getheader(f); a=fits.getdata(f).astype(float); m=fits.getdata(f.replace('_img','_msk')) if glob.glob(f.replace('_img','_msk')) else np.zeros(a.shape); W=WCS(H); t=H['P_MJD-OB']; y=(t-51544.5)/365.25-17.5; X=[]
    D=[]   # coordinates of some exposures are off: median shift of bright stars first
    for r in N[N.iso&(N.G<18.8)&(N.G>16.3)].itertuples():
        x,z=[float(v) for v in W.all_world2pix(r.ra,r.dec,0)]; i,j=int(round(z)),int(round(x))
        if 25<j<a.shape[1]-26 and 25<i<a.shape[0]-26: s=np.nan_to_num(a[i-20:i+21,j-20:j+21]); p=np.unravel_index(s.argmax(),s.shape); D.append((p[1]-20+j-x,p[0]-20+i-z))
    dx,dy=np.median(D,axis=0) if len(D)>4 else (0,0)
    for r in N[N.iso].itertuples():
        q=0 if r.pmra!=r.pmra else 1; x,z=[float(v) for v in W.all_world2pix(r.ra+(r.pmra if q else 0)*y/3.6e6/c,r.dec+(r.pmdec if q else 0)*y/3.6e6,0)]; x+=dx; z+=dy; i,j=int(round(z)),int(round(x))
        if not(32<j<a.shape[1]-33 and 32<i<a.shape[0]-33): continue
        s=a[i-32:i+33,j-32:j+33]; mm=m[i-9:i+10,j-9:j+10]; d=np.hypot(*(np.indices(s.shape)-32)); k=s[(d>22)&(d<32)&np.isfinite(s)]
        for _ in range(4): k=k[abs(k-np.median(k))<3*1.4826*np.median(abs(k-np.median(k)))]
        b=k.mean(); u,v=x-j+32,z-i+32; ii,jj=np.indices(s.shape)
        for _ in range(4): w=np.exp(-((jj-u)**2+(ii-v)**2)/2/2.2**2)*(s-b); u,v=(w*jj).sum()/w.sum(),(w*ii).sum()/w.sum()
        if not np.hypot(u-(x-j+32),v-(z-i+32))<3: continue
        fl=[ap(s,u,v,p/.263,b) for p in AP]; X.append(dict(f=f.split('/')[-1][2:-9],mjd=t,band=f.split('_')[-3],dx=dx,dy=dy,exp=H['P_EXPTIM'],see=H.get('FWHM',np.nan)*.263 if H.get('FWHM') else np.nan,sid=r.source_id,G=r.G,sky=k.std(),bad=int((mm>0).sum()),f0=fl[0],f1=fl[1],f2=fl[2],g=r.g,r=r.r,i=r.i,z=r.z))
    return X
if __name__=='__main__':
    F=sorted(glob.glob('dw/cut/A_*_img.fits'))
    with Pool(8) as p: d=pd.DataFrame([x for r in p.map(one,F) for x in r])
    d.to_csv('dphot.csv',index=False); print(len(F),'exposures',d.sid.nunique(),'stars; star normal PS1',N[N.source_id==S][list('griz')].values)
