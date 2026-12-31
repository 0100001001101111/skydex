"""Distance by comparison with long-period variables of the Large Magellanic Cloud (Gaia DR3) of the same period and colour; period errors and which period is which left open."""
import csv,numpy as np
v=np.array([[float(r[k] or 'nan') for k in ('frequency','phot_rp_mean_mag','phot_bp_mean_mag','pmra','pmdec','amplitude')] for r in csv.DictReader(open('lmc.csv'))]); v=v[np.isfinite(v).all(1)&(np.hypot(v[:,3]-1.85,v[:,4]-.3)<1)]; P=1/v[:,0]; c=v[:,2]-v[:,1]; rp=v[:,1]
print('LMC variables',len(v)); RP,C=18.734,2.35
for a,b in ((33,40),(180,206)):
    for lo,hi in ((1.9,2.8),(1.9,2.3),(2.3,2.8)):
        k=(P>a)&(P<b)&(c>lo)&(c<hi)
        if k.sum()<10: print(a,b,lo,hi,'few',k.sum()); continue
        q=np.percentile(rp[k],(2.5,16,50,84,97.5)); d=49.6*10**(.2*(RP-.03-(q-.2))); print('period %d-%d d, colour %.1f-%.1f: %d stars, RP in the LMC %.2f (%.2f to %.2f); distance %.0f kpc (68%%: %.0f to %.0f, 95%%: %.0f to %.0f)'%(a,b,lo,hi,k.sum(),q[2],q[1],q[3],d[2],d[1],d[3],d[0],d[4]))
k=(c>1.9)&(c<2.8); q=np.percentile(rp[k],(2.5,50,97.5)); print('all periods, same colour: RP %.2f %.2f %.2f'%tuple(q),'distance %.0f %.0f %.0f'%tuple(49.6*10**(.2*(RP-.03-(q-.2)))))
import astropy.units as u; from astropy.coordinates import SkyCoord,Galactocentric,galactocentric_frame_defaults as D
D.set('v4.0'); g=np.random.default_rng(1)
import astropy.coordinates as co
for d in (96,200,300,450):
    n=4000; s=SkyCoord(ra=np.full(n,245.29)*u.deg,dec=np.full(n,39.775713)*u.deg,distance=np.full(n,d)*u.kpc,pm_ra_cosdec=g.normal(-.51,.126*1.05,n)*u.mas/u.yr,pm_dec=g.normal(-.77,.135*1.05,n)*u.mas/u.yr,radial_velocity=g.normal(1600,20,n)*u.km/u.s).transform_to(Galactocentric()); X=np.array([s.x.to_value(u.kpc),s.y.to_value(u.kpc),s.z.to_value(u.kpc)]); V=np.array([s.v_x.value,s.v_y.value,s.v_z.value]); r=np.linalg.norm(X,axis=0); vt=np.linalg.norm(V,axis=0); vr=(X*V).sum(0)/r; t=-(X*V).sum(0)/vt**2; b=np.linalg.norm(X+V*t,axis=0)
    print('distance %d kpc: from the centre %.0f kpc, speed %.0f+-%.0f km/s, outward %.0f, sideways %.0f+-%.0f; closest straight-line pass by the centre %.0f kpc (2.5%%: %.0f), %.0f million years ago'%(d,r[0],vt.mean(),vt.std(),vr.mean(),np.sqrt(vt**2-vr**2).mean(),np.sqrt(vt**2-vr**2).std(),np.median(b),np.percentile(b,2.5),-np.median(t)*977.8))
