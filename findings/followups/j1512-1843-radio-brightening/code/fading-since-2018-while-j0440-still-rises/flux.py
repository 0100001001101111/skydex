# helper: fits the VLASS beam to one source in a quick-look image
import glob,json,csv,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import maximum_filter; from scipy.optimize import curve_fit
from cadc import P
def beam(x,y,A,x0,y0,s1,s2,th,b): c,s=np.cos(th),np.sin(th); u=(x-x0)*s+(y-y0)*c; v=(x-x0)*c-(y-y0)*s; return A*np.exp(-.5*((u/s1)**2+(v/s2)**2))+b
def load(f):
    h=fits.open(f)[0]; d=np.squeeze(h.data).astype(float); H=h.header; return d,WCS(H).celestial,H
def rms(d,x,y,r=60): z=d[max(0,y-r):y+r,max(0,x-r):x+r]; z=z[np.isfinite(z)]; m=np.median(z); return 1.4826*np.median(abs(z-m)),m
def meas(d,H,x,y,free=False,search=3):
    ix,iy=int(round(x)),int(round(y))
    if not(25<ix<d.shape[1]-25 and 25<iy<d.shape[0]-25): return None
    b=d[iy-search:iy+search+1,ix-search:ix+search+1]
    if not np.isfinite(d[iy-12:iy+13,ix-12:ix+13]).all(): return None
    j,i=np.unravel_index(np.argmax(b),b.shape); px,py=ix-search+i,iy-search+j; e,_=rms(d,px,py); px_=abs(H['CDELT1'])*3600; s1,s2,th=H['BMAJ']*3600/2.3548/px_,H['BMIN']*3600/2.3548/px_,np.radians(H['BPA'])
    Y,X=np.mgrid[py-8:py+9,px-8:px+9]; Z=d[py-8:py+9,px-8:px+9]
    try:
        p,_=curve_fit(lambda t,A,x0,y0,b:beam(X,Y,A,x0,y0,s1,s2,-th,b).ravel(),0,Z.ravel(),[b.max(),px,py,0])
        q,_=curve_fit(lambda t,A,x0,y0,a,c,h,b:beam(X,Y,A,x0,y0,a,c,h,b).ravel(),0,Z.ravel(),[b.max(),px,py,s1,s2,-th,0],maxfev=4000)
        tot=q[0]*abs(q[3]*q[4])/(s1*s2)
    except Exception: return None
    return dict(peak=d[py,px]*1e3,pt=p[0]*1e3,tot=tot*1e3,rms=e*1e3,x=p[1],y=p[2])
