"""TESS: light of A and of C (55 arcsec apart) in small apertures; strongest periods and dips."""
import zipfile,io,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
s=sys.argv[1]; z=zipfile.ZipFile('tc/s%s.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&(np.nanmedian(F,axis=(1,2))>1); t,F=t[k],F[k]; w=WCS(h[2].header); yy,xx=np.mgrid[:13,:13]; med=np.median(F,0); P={n:w.all_world2pix([c],0)[0] for n,c in dict(A=(118.796211,-43.875730),C=(118.785854,-43.862479)).items()}
D=[np.hypot(xx-p[0],yy-p[1]) for p in P.values()]; sky=(np.minimum(*D)>3.5)&(med<np.percentile(med,35)); b=np.median(F[:,sky],1); G=F-b[:,None,None]; dt=np.median(np.diff(t)); o=[]
for (n,p),r in zip(P.items(),D):
    L=G[:,r<1.3].sum(1); L/=np.median(L); m=max(1,int(round(.0208/dt))); q=len(t)//m*m; T=t[:q].reshape(-1,m).mean(1); y=np.median(L[:q].reshape(-1,m),1); y-=1
    c=np.array([np.median(y[abs(T-x)<1.5]) for x in T]) ; r_=y-c; g=abs(r_)<6*1.48*np.median(abs(r_)); T,r_=T[g],r_[g]; fr=np.arange(.4,23,.004); pw=[]; yy_=r_.copy()
    for _ in range(4): f=fr[LombScargle(T,yy_).power(fr).argmax()]; A=np.c_[np.ones(len(T)),np.cos(2*np.pi*f*T),np.sin(2*np.pi*f*T)]; bb=np.linalg.lstsq(A,yy_,rcond=None)[0]; pw.append((round(24/f,2),round(1e6*np.hypot(bb[1],bb[2])))); yy_=yy_-A@bb
    o.append('S%s %s rms %.0f ppm, periods (hours, ppm) %s; points below -1%%: %d'%(s,n,1e6*r_.std(),pw,(y-c<-.01).sum()))
print('\n'.join(o))
