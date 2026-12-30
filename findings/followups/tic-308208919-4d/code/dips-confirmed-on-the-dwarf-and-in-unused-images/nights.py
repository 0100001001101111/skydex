"""Next dips that can be watched from the ground: Sun below -15 deg, star above 35 deg at mid-dip."""
import numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation,AltAz,get_body; import astropy.units as u
P,T0,eP,eT=4.277488,2460054.0906,6e-6,.0014; c=SkyCoord(7.5417*u.deg,-34.4502*u.deg)
S={'Sutherland':(20.81,-32.38,1800),'Paranal':(-70.40,-24.63,2600),'Siding Spring':(149.07,-31.27,1150),'La Silla/Las Campanas':(-70.7,-29.1,2400)}
n=np.arange(312,360); b=T0+n*P
for k in n:
    t=Time(T0+k*P,format='jd',scale='tdb')
    for s,(lo,la,h) in S.items():
        L=EarthLocation(lon=lo*u.deg,lat=la*u.deg,height=h*u.m); tt=Time(t.jd,format='jd',scale='tdb',location=L); tt=tt-tt.light_travel_time(c); f=AltAz(obstime=tt,location=L)
        a=c.transform_to(f).alt.deg; z=get_body('sun',tt).transform_to(f).alt.deg
        if a>30 and z<-12: print(k,tt.utc.iso[:16],s,'altitude %.0f sun %.0f  +-%.0f min'%(a,z,1440*np.hypot(eT,k*eP)))
