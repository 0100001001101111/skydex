"""Brightness of the star in every image, from the pixels, against neighbours in the same image; for several circle sizes. Also its place on the chip and masked pixels. -> phot.csv"""
import glob,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.filterwarnings('ignore'); N=pd.read_csv('near.csv').sort_values('sep'); N=N[(N.sep<140)&(N.g<18.6)]; R=(1.5,2.5,4.,6.)
def ap(a,x,y,r,b):
    i,j=np.indices(a.shape); d=np.hypot(j-x,i-y); w=np.clip(r+.5-d,0,1); return (w*(a-b)).sum()
def one(f):
    try:
        h=fits.open(f)[0]; m=fits.open(f.replace('sciimg','mskimg'))[0].data; H=h.header; a=h.data.astype(float); W=WCS(H); t=H['OBSMJD']; y=(2017.5-(2000+(t-51544.5)/365.25)); X=[]
        for r in N.itertuples():
            ra=r.ra-(r.pmra or 0)*y/3.6e6/np.cos(np.radians(r.dec)); de=r.dec-(r.pmdec or 0)*y/3.6e6; x,z=W.all_world2pix(ra,de,0); x,z=float(x),float(z); i,j=int(round(z)),int(round(x))
            if not(12<j<a.shape[1]-13 and 12<i<a.shape[0]-13): continue
            s=a[i-12:i+13,j-12:j+13]; q=np.hypot(*np.indices(s.shape)-12); b=np.nanmedian(s[q>8]); u,v=x-j+12,z-i+12
            jj,ii=np.meshgrid(np.arange(25),np.arange(25)); 
            for _ in range(4): w=np.exp(-((jj-u)**2+(ii-v)**2)/2/1.5**2)*(s-b); u,v=(w*jj).sum()/w.sum(),(w*ii).sum()/w.sum()
            fl=[ap(s,u,v,r_,b) for r_ in R]; X.append(dict(f=f[3:],mjd=t,field=H['FIELDID'],band=H['FILTER'],see=H.get('SEEING'),sid=r.source_id,g=r.g,c=r.bp_rp,dx=u-12-(x-j),dy=v-12-(z-i),bad=int((m[i-3:i+4,j-3:j+4]&6141>0).sum()),px=x-H.get('LTV1',0) if 'LTV1' in H else x,X=H['CRPIX1'],b=b,noise=1.48*np.nanmedian(abs(s[q>8]-b)),pk=np.nanmax(s[9:16,9:16])-b,**{f'f{r_}':v_ for r_,v_ in zip(R,fl)}))
        return X
    except Exception as e: return [dict(f=f[3:],err=repr(e)[:80])]
if __name__=='__main__':
    F=sorted(glob.glob('im/*sciimg.fits'))
    with Pool(8) as p: L=[x for r in p.map(one,F) for x in r]
    d=pd.DataFrame(L); d.to_csv('phot.csv',index=False); print(len(F),'images',d.sid.nunique(),'stars'); print(d.err.value_counts().head() if 'err' in d else 'no errors')
