# depth of the eclipses in blue and red light: ZTF g and r, ASAS-SN g and V, Gaia BP, G, RP, folded on the timetable of the entry
import json,csv,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
P,T0=8.360098,1718.573; C=SkyCoord(317.23957082*u.deg,48.006745621*u.deg)
def bary(jd,site): t=Time(jd,format='jd',scale='utc',location=EarthLocation.from_geodetic(*site)); return (t.tdb+t.light_travel_time(C)).jd-2457000
PAL=(-116.8630*u.deg,33.3558*u.deg,1700*u.m); HAW=(-156.25*u.deg,20.7*u.deg,3000*u.m)
def flat(t,f,e,group,win=12.,dur=.45):  # divide by a running median over 'win' days made from points outside the eclipses, per camera
    o=np.full(len(t),np.nan); ph=(t-T0+P/2)%P-P/2; out=abs(ph)>dur
    for g in np.unique(group):
        k=np.where(group==g)[0]; q=k[out[k]]
        for i in k:
            w=q[(abs(t[q]-t[i])<win)&(q!=i)]
            if len(w)>=5: o[i]=f[i]/np.median(f[w])
    return o
def load():
    D={}; d=json.load(open('lc/ztf.json'))
    for b in('zg','zr'):
        t,f,e,g=[],[],[],[]
        for k,v in d.items():
            if v['meta']['filter']==b:
                for x in v['lc']: t.append(x['mjd']+2400000.5); m=x['mag']; f.append(10**(-.4*(m-14))); e.append(x['magerr']*f[-1]*.921); g.append(k)
        D['ZTF '+b[1]]=(bary(np.array(t)+15/86400,PAL),np.array(f),np.array(e),np.array(g))
    R=list(csv.DictReader(open('lc/asas.csv')))
    return D,R
if __name__=='__main__':
    D,R=load(); print({k:(len(v[0]),np.ptp(v[0])) for k,v in D.items()}); print(R[0])
    for k,(t,f,e,g) in D.items():
        r=flat(t,f,e,g); ok=np.isfinite(r); ph=((t-T0+P/2)%P-P/2)[ok]; r=r[ok]; n=np.floor((t[ok]-T0+P/2)/P).astype(int)
        s=1.4826*np.median(abs(r[abs(ph)>.5]-1)); print(k,'points',len(r),'scatter',round(s,4))
        for a in np.arange(-.5,.5,.1): q=(ph>=a)&(ph<a+.1); print('  %+.2f d: %.4f +- %.4f (%d) | even %.4f odd %.4f'%(a+.05,np.median(r[q]),1.25*s/np.sqrt(q.sum()),q.sum(),np.median(r[q&(n%2==0)]),np.median(r[q&(n%2==1)])))
