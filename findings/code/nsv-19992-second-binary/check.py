"""Run with Python 3, numpy, scipy, requests, astropy. Fetches two small public IUE spectra."""
from pathlib import Path
import requests
from io import BytesIO
import numpy as np
from scipy.constants import h,c,k,sigma,parsec,electron_volt
from scipy.integrate import quad
from astropy.io import fits
from astropy.timeseries import LombScargle
folder=Path(__file__).resolve().parent
d=np.genfromtxt(folder/'velocities.csv',delimiter=',',names=True)
f=np.linspace(.002,2,100000)
p=LombScargle(d['bjd'],d['velocity']).power(f)
print('Periodogram maximum in days',1/f[p.argmax()])
print('Median absolute residual, count within 3 km/s',np.median(abs(d['delta'])),sum(abs(d['delta'])<3))
def photons(T,L):
 return L*3.828e26*15/np.pi**4/(k*T)*quad(lambda x:x*x/np.expm1(x),13.6*electron_volt/(k*T),160)[0]
def flux(lam,T,L,ebv=.4,dist=2471):
 # CCM 1989, far UV, 5.9 <= inverse microns <= 8.0, Rv=3.1
 x=1e4/lam;y=x-5.9
 a=1.752-.316*x-.104/((x-4.67)**2+.341)-.04473*y**2-.009779*y**3
 b=-3.09+1.825*x+1.206/((x-4.62)**2+.263)+.213*y**2+.1207*y**3
 m=lam*1e-10
 B=2*h*c*c/m**5/np.expm1(h*c/(m*k*T))
 return 1e-7*np.pi*B*(L*3.828e26/(4*np.pi*sigma*T**4))/(dist*parsec)**2*10**(-.4*ebv*(3.1*a+b))
q=sum(photons(T,4.1**2*(T/5772)**4) for T in [9250,9150])
print('A pair blackbody photons/s above 13.6 eV',q)
for mass,T,L in [(.605,140000,700),(.64,160000,600)]:
 print('Mass, inclination in degrees, ionizing photons/s, ratio',mass,np.degrees(np.arcsin(.459714/mass)),photons(T,L),photons(T,L)/q)
 for ebv in [.35,.4,.45]:
  print('E(B-V), median model flux in 1250-1450 A',ebv,np.median(flux(np.arange(1250,1450),T,L,ebv)))
for obs in ['swp39086','swp41915']:
 url='https://archive.stsci.edu/pub/vospectra/iue2/'+obs+'mxlo_vo.fits'
 with fits.open(BytesIO(requests.get(url,timeout=45).content)) as hd:
  s=hd[1].data[0];w=s['WAVE'];good=(s['QUALITY']==0)&(w>=1250)&(w<1450)
  bins=np.array([np.mean(s['FLUX'][good&(w>=a)&(w<a+10)]) for a in range(1250,1450,10)])
  print(obs,good.sum(),'median pixel flux, median & scatter of 10 A means, median pixel uncertainty',np.median(s['FLUX'][good]),np.median(bins),np.std(bins,ddof=1),np.median(s['SIGMA'][good]))
