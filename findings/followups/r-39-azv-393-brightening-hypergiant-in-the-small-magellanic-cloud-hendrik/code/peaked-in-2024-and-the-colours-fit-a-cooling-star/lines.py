"""Reads X-shooter spectra and finds the speed of the star from helium lines."""
import numpy as np
from astropy.io import fits
C=299792.458
def spec(f):
    d=fits.open(f)[1].data; w=np.ravel(d['WAVE'][0]).astype(float); y=np.ravel(d['FLUX'][0]).astype(float); w=w*(10 if w.max()<3000 else 1); g=np.isfinite(y); return w[g],y[g]
def vel(w,y):   # speed from He I 4387.93, 4143.76, 4471.48 deepest points
    o=[]
    for l in (4387.93,4143.76,4009.26): i=np.abs(w-l*(1+150/C))<3.5; x=w[i]; s=np.convolve(y[i],np.ones(5)/5,'same')[3:-3]; o.append((x[3:-3][s.argmin()]/l-1)*C)
    return np.median(o)
