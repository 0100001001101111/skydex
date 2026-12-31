"""Dips at the TESS clock in ZTF, ASAS-SN and Gaia light; shuffled clocks give the error."""
import numpy as np,csv,io,sys
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from light import C,shape,ph
G={'352804248':('2697940095608824832',322.844991,3.106049,.057,.5),'423270845':('2665201037380345472',348.330223,7.146894,.111,.5),'91027771':('2844956860511468672',348.891964,27.199188,.075,.5)}
def tobjd(jd,ra,dec,site,helio=False):
    c=SkyCoord(ra*u.deg,dec*u.deg)
    if helio: t=Time(jd,format='jd',scale='utc'); return (t.tdb).jd-2457000
    t=Time(jd,format='jd',scale='utc',location=site); return (t.tdb+t.light_travel_time(c)).jd-2457000
def gaia(s,b):
    t,f,e=[],[],[]
    for r in csv.DictReader(open(f'd/EPOCH_PHOTOMETRY_{s}.csv')):
        try: t.append(float(r[f'{b}_obs_time'])-1802.5); f.append(float(r[f'{b}_flux'])); e.append(float(r[f'{b}_flux_error']))
        except ValueError: continue
    t,f,e=map(np.array,(t,f,e)); k=np.isfinite(t*f*e)&(e>0); t,f,e=t[k],f[k],e[k]
    m=np.median(f); return t,f/m-1,e/m
def ztf(T,b,ra,dec):
    L=open(f'd/ztf_{b}_{T}.csv').read(); R=list(csv.DictReader(io.StringIO(L))); o=[]
    from collections import defaultdict
    g=defaultdict(list)
    for r in R:
        if 3600*np.hypot((float(r['ra'])-ra)*np.cos(np.radians(dec)),float(r['dec'])-dec)<1.5: g[r['oid']].append((float(r['hjd']),float(r['mag']),float(r['magerr'])))
    for v in g.values():
        if len(v)<30: continue
        v=np.array(v); f=10**(-.4*(v[:,1]-np.median(v[:,1])))-1; o.append(np.c_[tobjd(v[:,0],ra,dec,None,True),f,v[:,2]])
    return np.concatenate(o).T if o else None
def asas(s,ra,dec):
    L=[l for l in open(f'd/asas_{s}.csv') if not l.startswith('#')]; R=list(csv.DictReader(L)); return R
def clean(t,f,e):
    k=np.ones(len(t),bool)
    for _ in range(5): sd=1.4826*np.median(np.abs(f[k]-np.median(f[k]))); k=(f-np.median(f)<4*sd)&(f-np.median(f)>-max(4*sd,.03))
    f=f-np.median(f[k]); sd=1.4826*np.median(np.abs(f[k])); return t[k],f[k],np.maximum(e[k],0)*0+np.sqrt(np.maximum(sd**2,0)),sd
def depth(t,f,w,P,T0,k,b,L,ex): S=shape(ph(t,P,T0)*24,k,b,L,ex=ex); S=S/np.abs(shape(np.zeros(1),k,b,L,ex=.05))[0]; W=1/w**2; a=(W*S*S).sum()-(W*S).sum()**2/W.sum(); q=(W*S*f).sum()-(W*S).sum()*(W*f).sum()/W.sum(); return q/a if a>0 else np.nan, a, (S<-.5).sum()
def test(name,t,f,e,T,ex=.02):
    P,T0,L=C[T]; k,b=G[T][3:]; L={'352804248':6.3,'423270845':2.78,'91027771':6.2}[T]; n0=len(t); t,f,w,sd=clean(t,f,e); d,a,n=depth(t,f,w,P,T0,k,b,L,ex); rng=np.random.default_rng(1); Z=[]
    for x in rng.uniform(L/24,P-L/24,2000): z=depth(t,f,w,P,T0+x,k,b,L,ex); Z.append(z[0]*np.sqrt(z[1]))
    Z=np.array(Z); Z=Z[np.isfinite(Z)]; s=1.4826*np.median(np.abs(Z-np.median(Z))); print('%s %-9s points %d of %d scatter %.2f%% in dip %d: depth %+.2f +- %.2f %% ; shuffled clocks as strong %d of %d'%(T,name,len(t),n0,100*sd,n,100*d,100*s/np.sqrt(a),(Z>=d*np.sqrt(a)).sum(),len(Z)))
if __name__=='__main__':
    for T,(s,ra,dec,*_) in G.items():
        for b in ('g','bp','rp'): t,f,e=gaia(s,b); test('Gaia '+b,t,f,e,T)
        for b in 'gr':
            z=ztf(T,b,ra,dec)
            if z is not None and len(z[0])>50: test('ZTF '+b,*z,T)
