"""Line strengths (equivalent width, Angstrom) in every single SDSS exposure, no model spectra.
Straight continuum between two side bands. Errors from the pixel errors."""
import numpy as np,glob,csv
from astropy.io import fits
L={'Ha':(6564.6,60,80,140),'Hb':(4862.7,50,65,110),'Hg':(4341.7,40,48,70),'Hd':(4102.9,35,42,60),
 'He4471':(4472.7,25,30,50),'He5876':(5877.2,30,38,75),'He6678':(6680,25,30,60),'He5016':(5017.1,18,22,40),'He4922':(4923.3,14,18,30)}
out=open('ew.csv','w',newline=''); w=csv.writer(out); w.writerow(['file','exposure','time_mjd','line','ew','err'])
for f in sorted(glob.glob('sp/*.fits')):
    h=fits.open(f); z=0
    for x in h[4:]:
        lam=10**x.data['loglam']; fl=x.data['flux'].astype(float); iv=x.data['ivar'].astype(float)
        t=(x.header['TAI-BEG']+x.header['EXPTIME']/2)/86400
        for n,(c,hw,a,b) in L.items():
            d=lam-c; s=(abs(d)>a)&(abs(d)<b)&(iv>0); m=abs(d)<=hw
            if lam.min()>c-b or lam.max()<c+b or s.sum()<15 or (iv[m]>0).mean()<.9: continue
            A=np.vander(d[s]/b,2); W=iv[s]; C=np.linalg.inv(A.T@(A*W[:,None])); p=C@(A.T@(W*fl[s]))
            B=np.vander(d[m]/b,2); co=B@p; g=iv[m]>0; dl=abs(np.gradient(lam))[m]
            y=np.where(g,1-fl[m]/co,0); ew=(y*dl).sum(); v=(dl[g]**2/iv[m][g]/co[g]**2).sum()
            J=((fl[m]/co**2)[:,None]*B*dl[:,None])[g].sum(0); v+=J@C@J
            w.writerow([f[3:-5],x.name[:11],f'{t:.5f}',n,f'{ew:.3f}',f'{v**.5:.3f}'])
out.close()
