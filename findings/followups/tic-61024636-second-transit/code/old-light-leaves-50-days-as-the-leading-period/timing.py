"""The score of 50.07 days for each middle time t2 of the HATPI dip, and the height of the star in Chile on 1 June 2027"""
import numpy as np,test as q,joint as j
for x in (3105.742,3105.75,3105.76,3105.767,3105.773,3105.78):
    w=q.lnodds(j.PW,(x-q.T1)/21,x,q.D*.98); a=j.asl(j.V0,21)[abs(q.G-x).argmin()]; print('t2 %.3f: SuperWASP %.2f ASAS-SN %.2f'%(x,w,a))
k=q.W.argmax(); s,d=q.lnodds(j.PW,(q.G[k]-q.T1)/21,q.G[k],q.D*.98,detail=True); print([(round(x[1],2),round(x[3],1),round(x[4],1)) for x in d])
x=[(e[3],e[4]) for e in d]; import pandas as pd; r=pd.read_csv('asas.csv').set_index('n').loc[21]; x.append((r.depth,r.err)); x=np.array(x); u=1/x[:,1]**2; print('all depths of 50.07 d together %.1f +- %.1f mmag'%((x[:,0]*u).sum()/u.sum(),u.sum()**-.5))
from astropy.time import Time; from astropy.coordinates import EarthLocation,SkyCoord,AltAz; import astropy.units as U
L=EarthLocation.from_geodetic(-70.70,-29.01,2380); c=SkyCoord(286.29476,-42.22213,unit='deg')
for t in ('2027-06-01 04:20','2027-06-01 06:56','2027-06-01 09:30'): print(t,'height in Chile %.0f deg'%c.transform_to(AltAz(obstime=Time(t),location=L)).alt.deg)
