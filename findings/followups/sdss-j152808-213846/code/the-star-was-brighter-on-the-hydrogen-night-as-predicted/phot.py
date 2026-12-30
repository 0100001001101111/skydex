"""ZTF light curve to the newest date: period, g maximum, phase in 2006/2011, odd-even test for a doubled period, colour"""
import pandas as pd,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
s=SkyCoord(232.034180,21.646378,unit='deg'); loc=EarthLocation.from_geodetic(-116.86,33.36,1700)
D={}
for b in'gri':
    try: d=pd.read_csv(f'z_{b}.csv')
    except Exception: continue
    d=d[(d.catflags==0)|(d.catflags<32768)]; t=Time(d.mjd.values+d.exptime.values/172800,format='mjd',scale='utc',location=loc)
    d=d.assign(hjd=(t+t.light_travel_time(s,'heliocentric')).jd,m=d.mag-d.groupby('oid').mag.transform('median')); d=d[d.groupby('oid').mag.transform('size')>15]
    r=d.m; d=d[abs(r)<.6]; D[b]=d; print(b,len(d),Time(d.mjd.min(),format='mjd').iso[:10],Time(d.mjd.max(),format='mjd').iso[:10],'median error',d.magerr.median())
    d[['hjd','oid','m','magerr']].round(5).to_csv(f'lc_{b}.csv',index=False)
P0,T0=.25449841,2459500.55775
def X(t,P,n): 
    x=2*np.pi*(t-T0)/P; return np.column_stack([np.ones(len(t))]+[f(k*x) for k in range(1,n+1) for f in(np.cos,np.sin)])
def chi(f,n=2,par=False):
    c=0;pp={}
    for b,d in D.items():
        A=X(d.hjd.values,1/f,n); w=1/np.hypot(d.magerr,.01); p,*_=np.linalg.lstsq(A*w.values[:,None],d.m*w,rcond=None); c+=(((d.m-A@p)*w)**2).sum(); pp[b]=p
    return (c,pp) if par else c
f0=1/P0; F=f0+np.arange(-60,61)*1e-6; c=np.array([chi(f) for f in F]); i=c.argmin(); q=np.polyfit(F[i-8:i+9]-F[i],c[i-8:i+9],2); fb=F[i]-q[1]/2/q[0]; n=sum(map(len,D.values())); e=np.sqrt(1/q[0]*c.min()/n)
print(f'frequency {fb:.7f} ± {e:.7f} (entry 3.9292954 ± 0.0000037), P {1/fb:.8f}, chi2 {c.min():.0f} for {n}')
c1,pp=chi(fb,2,True); ph=np.linspace(0,1,2001); 
for b,p in pp.items():
    m=X(T0+ph/fb,1/fb,2)@p; print(b,'peak-to-peak',round(np.ptp(m),3),'max at phase',ph[m.argmin()],'semi-amp',round(np.hypot(p[1],p[2]),4))
def model(b,p): return X(T0+np.asarray(p)/fb,1/fb,2)@pp[b]-pp[b][0]
import json; json.dump({'f':fb,'fe':e,'T0':T0,'p':{b:list(v) for b,v in pp.items()}},open('fit.json','w'))
E=pd.read_csv('exposures.csv'); E['ph']=((E.hjd_minus_2450000+2450000-T0)*fb)%1; g=model('g',E.ph); r=model('r',E.ph); E['g']=g;E['r']=r; print(E[['date_utc','ph','phase','f_visible_H','g','r']].round(3))
# doubled period: do odd and even cycles differ?
c2=chi(fb/2,4); print('doubled period, 4 terms: chi2 drop',round(c1-c2,1),'for',4*len(D),'extra terms; error scale',round(c1/n,2))
# alias check
G=np.arange(.5,12,2e-5); 
