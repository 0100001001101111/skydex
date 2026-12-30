import numpy as np,glob
from astropy.io import fits
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
F=[f for f in 'vZ vY vJ vH 2J 2H 2K'.split() if __import__('os').path.getsize(f'im/{f}.fits')>5000]; g,a=p.subplots(2,6,figsize=(18,6)); a=a.ravel(); px=.0084*3600/150
for x,f in zip(a,F):
    d=np.squeeze(fits.getdata(f'im/{f}.fits')).astype(float); b=np.nanmedian(d); z=d-b; Y,X=np.mgrid[:150,:150]; r=np.hypot(X-74.5,Y-74.5)*px; m=(r<4)&np.isfinite(z); w=np.clip(z,0,None)*m; w=np.nan_to_num(w); q=w>.3*w.max(); w=w*q; print(f,'centroid E %.2f N %.2f arcsec; peak %.0f; width %.2f'%(-((X*w).sum()/w.sum()-74.5)*px,((Y*w).sum()/w.sum()-74.5)*px,np.nanmax(z*m),np.sqrt((((X-(X*w).sum()/w.sum())**2+(Y-(Y*w).sum()/w.sum())**2)*w).sum()/w.sum())*px))
    x.imshow(np.arcsinh(z/np.nanstd(z)*3),origin='lower',cmap='gray'); x.set_title(f); x.plot(74.5,74.5,'r+')
p.tight_layout(); p.savefig('im.png',dpi=60)
