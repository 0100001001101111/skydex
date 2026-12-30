"""Controls for the wave of TIC 28438952: other stars of its own images and the other two candidates at the same period and timing; the light curve published by the entry; the speed that such a mass would give"""
import numpy as np,pandas as pd
import tess
from tide import *
k=K.loc['P2']; Z={}
def field(ap=1.5):
    out={}
    for s in(56,83):
        z=zipfile_load(s); t,F,x,y=z; M=np.median(F,0); Y,X=np.mgrid[:15,:15]; R0=np.hypot(X-x,Y-y); dark=(R0>3.5)&(M<np.percentile(M[R0>3.5],35)); sky=np.median(F[:,dark]-M[dark],1); m0=np.median(M[dark]); pk=[(M[i,j],i,j) for i in range(2,13) for j in range(2,13) if M[i,j]==M[i-1:i+2,j-1:j+2].max() and R0[i,j]>3.2]; out[s]=(t,F,M,sky,m0,x,y,sorted(pk,reverse=True)[:6])
    return out
def zipfile_load(s):
    import zipfile,io
    from astropy.io import fits
    from astropy.wcs import WCS
    Zf=zipfile.ZipFile(f'tc/P2_{s}.zip'); h=fits.open(io.BytesIO(Zf.read([a for a in Zf.namelist() if a.endswith('.fits')][0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); q=(d['QUALITY']==0)&np.isfinite(t)&(t>0)&np.isfinite(F).all((1,2)); x,y=WCS(h[2].header).all_world2pix(S['P2'][1],S['P2'][2],0); return t[q],F[q],float(x),float(y)
f=field(); Y,X=np.mgrid[:15,:15]
for s,(t,F,M,sky,m0,x,y,pk) in f.items():
    for v,i,j in pk:
        ap=np.hypot(X-j,Y-i)<1.5; L=(M-m0)[ap].sum(); l=1+(F-M-sky[:,None,None])[:,ap].sum(1)/L; b=np.floor(t*72).astype(int); u,q,c=np.unique(b,return_inverse=True,return_counts=True); T=np.bincount(q,t)/c; G=np.bincount(q,l)/c; a=amp([(T,G)],k.P,k['T']); print('sector %d, other light at pixel (%d,%d), %.2f times as bright: %+.0f+-%.0f ppm; in units of the light of the star %+.0f'%(s,j,i,L/(M-m0)[np.hypot(X-x,Y-y)<1.5].sum(),*a,a[0]*L/(M-m0)[np.hypot(X-x,Y-y)<1.5].sum()))
for n in('P1','P3'): print('star',n,'at the period and timing of TIC 28438952: %+.0f+-%.0f ppm'%amp(data(n,1.5),k.P,k['T']))
d=pd.read_csv('src/lightcurves.csv'); d=d[d.tic==28438952]; D=[]
for s,g in d.groupby('tess_sector'):
    t=g.bjd_tdb_minus_2457000.values; x=(t-k['T']+k.P/2)%k.P-k.P/2; o=np.abs(x)>k.T14h/48+.02; D.append((t[o],g.relative_brightness.values[o]))
print('light curve of the entry: %+.0f+-%.0f ppm (its smoothing takes out slow waves); planted 600 ppm on top is only smoothed by our own fit'%amp(D,k.P,k['T']))
m=307/638*100; K_=28.4329*m/.92**(2/3)*(k.P/365.25)**(-1/3)/1000; print('mass from the wave %.0f+-%.0f Jupiters; speed it needs %.1f km/s; Gaia (entry) -1.8+-3.0 km/s = %.0f+-%.0f Jupiters'%(m,103/638*100,K_,-1.8*m/K_,3*m/K_))
