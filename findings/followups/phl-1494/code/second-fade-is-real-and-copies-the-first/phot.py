"""Brightness of the star and of all neighbours in every image, from the pixels, in circles of several sizes -> phot.csv"""
import glob,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.filterwarnings('ignore'); N=pd.read_csv('near.csv').sort_values('sep'); S=5106303390063163008; N=N[(N.sep<350)&(N.g<18.2)&(N.g>13.5)]; R=(1.5,2.5,4.,6.)
A=pd.read_csv('near.csv'); N=N[[((np.hypot((A.ra-r.ra)*np.cos(np.radians(r.dec)),A.dec-r.dec)*3600<9)&(A.g<r.g+3.5)).sum()==1 for r in N.itertuples()]]
def ap(a,x,y,r,b): i,j=np.indices(a.shape); return (np.clip(r+.5-np.hypot(j-x,i-y),0,1)*(a-b)).sum()
def one(f):
    try:
        h=fits.open(f)[0]; H=h.header; a=h.data.astype(float); W=WCS(H); t=H['OBSMJD']; y=(t-51544.5)/365.25+2000-2017.5; X=[]
        for r in N.itertuples():
            x,z=[float(v) for v in W.all_world2pix(r.ra+(r.pmra or 0)*y/3.6e6/np.cos(np.radians(r.dec)),r.dec+(r.pmdec or 0)*y/3.6e6,0)]; i,j=int(round(z)),int(round(x))
            if not(14<j<a.shape[1]-15 and 14<i<a.shape[0]-15): continue
            s=a[i-14:i+15,j-14:j+15]; q=np.hypot(*(np.indices(s.shape)-14)); k=s[(q>9)&np.isfinite(s)]; b=np.median(k); k=k[abs(k-b)<4*1.48*np.median(abs(k-b))]; b=k.mean(); u,v=x-j+14,z-i+14; ii,jj=np.indices(s.shape); s=np.nan_to_num(s,nan=b)
            for _ in range(4): w=np.exp(-((jj-u)**2+(ii-v)**2)/2/1.5**2)*(s-b); u,v=(w*jj).sum()/w.sum(),(w*ii).sum()/w.sum()
            if np.hypot(u-(x-j+14),v-(z-i+14))>1.5: continue
            X.append(dict(f=f[3:],mjd=t,band=H['FILTERID'] if 'FILTERID' in H else 0,see=H['SEEING'],air=H.get('AIRMASS'),sid=r.source_id,g=r.g,c=r.bp_rp,sep=r.sep,b=b,n=k.std(),**{f'f{r_}':ap(s,u,v,r_,b) for r_ in R}))
        return X
    except Exception as e: return [dict(f=f[3:],err=repr(e)[:80])]
if __name__=='__main__':
    F=sorted(glob.glob('im/*sciimg.fits'))
    with Pool(8) as p: d=pd.DataFrame([x for r in p.map(one,F) for x in r])
    d.to_csv('phot.csv',index=False); print(len(F),'images',d.sid.nunique(),'stars',len(N)); print(d.err.value_counts().head() if 'err' in d else 'no errors')
