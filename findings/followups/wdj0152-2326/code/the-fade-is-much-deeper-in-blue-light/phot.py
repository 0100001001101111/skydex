"""ZTF: forced brightness of the star and of field stars in every image; positions from Gaia, shifted by the median offset of bright stars -> phot.csv"""
import glob,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.filterwarnings('ignore'); A=pd.read_csv('near.csv'); S=5134239605407145216; c=np.cos(np.radians(-23.44)); R=(1.5,2.,2.5,3.5)
N=A[(A.sep<205)&(A.g<20.9)&(A.g>13.5)]; N=N[[((np.hypot((A.ra-r.ra)*c,A.dec-r.dec)*3600<6)&(A.g<r.g+2.5)).sum()==1 for r in N.itertuples()]].fillna({'pmra':0,'pmdec':0})
def ap(a,x,y,r,b): i,j=np.indices(a.shape); return (np.clip(r+.5-np.hypot(j-x,i-y),0,1)*(a-b)).sum()
def one(f):
    h=fits.open(f)[0]; H=h.header; a=h.data.astype(float); W=WCS(H); t=H['OBSMJD']; y=(t-51544.5)/365.25-17.5; L=[]; D=[]
    for r in N.itertuples():
        x,z=[float(v) for v in W.all_world2pix(r.ra+r.pmra*y/3.6e6/c,r.dec+r.pmdec*y/3.6e6,0)]; i,j=int(round(z)),int(round(x))
        if not(14<j<a.shape[1]-15 and 14<i<a.shape[0]-15): continue
        s=a[i-14:i+15,j-14:j+15]; q=np.hypot(*(np.indices(s.shape)-14)); k=s[(q>8)&np.isfinite(s)]
        if len(k)<100 or not np.isfinite(s[q<5]).all(): continue
        for _ in range(3): k=k[abs(k-np.median(k))<3*1.4826*np.median(abs(k-np.median(k)))]
        L.append((r,s,k.mean(),k.std(),x-j+14,z-i+14))
        if r.g<18.3:
            u,v=x-j+14,z-i+14; ii,jj=np.indices(s.shape)
            for _ in range(5): w=np.exp(-((jj-u)**2+(ii-v)**2)/2/1.5**2)*(s-k.mean()); u,v=(w*jj).sum()/w.sum(),(w*ii).sum()/w.sum()
            D.append((u-(x-j+14),v-(z-i+14)))
    if len(D)<4: return []
    dx,dy=np.median(D,axis=0)
    return [dict(f=f[3:],mjd=t,band=f.split('_')[3],see=H['SEEING'],sid=r.source_id,g=r.g,c=r.bp_rp,sky=sd,dx=dx,dy=dy,**{f'f{p}':ap(s,u+dx,v+dy,p,b) for p in R}) for r,s,b,sd,u,v in L]
if __name__=='__main__':
    F=sorted(glob.glob('im/*sciimg.fits'))
    with Pool(8) as p: d=pd.DataFrame([x for r in p.map(one,F) for x in r])
    d.to_csv('phot.csv',index=False); print(len(F),'images,',d.f.nunique(),'used,',d.sid.nunique(),'stars; star in',(d.sid==S).sum())
