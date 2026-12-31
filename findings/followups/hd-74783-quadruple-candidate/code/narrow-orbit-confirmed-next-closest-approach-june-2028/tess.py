"""TESS light of HD 215532: small aperture against the sky, and the periods in it."""
import zipfile,io,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
s=sys.argv[1]; z=zipfile.ZipFile('tc/s%s.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&(np.nanmedian(F,axis=(1,2))>1); t,F=t[k],F[k]; w=WCS(h[2].header); px=w.all_world2pix([(131.470231,-6.966505)],0)[0]
yy,xx=np.mgrid[:11,:11]; r=np.hypot(xx-px[0],yy-px[1]); med=np.median(F,0); b=np.median(F[:,(r>4.2)&(med<np.percentile(med,35))],1); L=(F-b[:,None,None])[:,r<3.2].sum(1); n=max(1,int(round(1/24/np.median(np.diff(t))))); m=len(t)//n*n; T=t[:m].reshape(-1,n).mean(1); L=np.median(L[:m].reshape(-1,n),1); L/=np.median(L); g=abs(L-np.median(L))<.02; np.savetxt('lc_%s.csv'%s,np.c_[T[g],L[g]],fmt='%.6f',delimiter=',',header='t,f',comments='')
print('S'+s,'star at',px.round(1),len(T),'hours, rms %.0f ppm'%(1e6*np.std(L[g])))
