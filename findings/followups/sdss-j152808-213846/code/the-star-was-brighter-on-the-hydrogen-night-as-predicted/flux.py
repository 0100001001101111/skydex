"""Brightness of every fibre in every exposure (synthetic g and r bands), from the single-exposure spectra"""
import numpy as np,glob,csv
from astropy.io import fits
B={'g':('B1','b1',4000,5500),'r':('R1','r1',6000,7000),'rb':('R1','r1',7000,8500)}
w=csv.writer(open('flux.csv','w',newline='')); w.writerow('file exposure time_mjd band flux raw err lambda_eff cls xf yf'.split())
for f in sorted(glob.glob('sp/*.fits')):
    h=fits.open(f); s=h[2].data
    le=s['LAMBDA_EFF'][0] if 'LAMBDA_EFF' in s.names else 0; xf=s['XFOCAL'][0]; yf=s['YFOCAL'][0]
    for x in h[4:]:
        for b,(a,_,lo,hi) in B.items():
            if not x.name.startswith(a[0]): continue
            lam=10**x.data['loglam']; m=(lam>lo)&(lam<hi)&(x.data['ivar']>0)&(abs(lam-5577)>15)&(abs(lam-6301)>10)&(abs(lam-6364)>10)
            if m.sum()<300: continue
            W=abs(np.gradient(lam))[m]; fl=x.data['flux'][m].astype(float); 
            c=x.data['calib'][m].astype(float); q=np.isfinite(c)&(c>0)
            w.writerow([f[3:-5],x.name[3:11],f"{(x.header['TAI-BEG']+x.header['EXPTIME']/2)/86400:.5f}",b,(fl*W).sum()/W.sum(),(fl/c)[q].sum()/q.sum(),((W**2/x.data['ivar'][m]).sum())**.5/W.sum(),le,s['CLASS'][0],xf,yf])
