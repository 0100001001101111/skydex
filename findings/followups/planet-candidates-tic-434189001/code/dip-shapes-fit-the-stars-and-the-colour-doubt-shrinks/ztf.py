"""Dip of each star in ZTF g, r, i with the TESS clock and shape. Every image is corrected with the median of 10-40 neighbours; controls: wrong phases of the same star, and the neighbours at the same times"""
import numpy as np,pandas as pd
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
from tess import trap,mad,S
K=pd.read_csv('clock.csv'); K=K[K.circle==2.].set_index('star'); pal=EarthLocation.of_site('Palomar') if 0 else EarthLocation.from_geodetic(-116.863,33.356,1712); O=[]
def series(n,b):
    d=pd.read_csv(f'ztf_{n}_{b}.csv'); ra,de=S[n][1:3]; d['s']=np.hypot((d.ra-ra)*np.cos(np.radians(de)),d.dec-de)*3600; me=d.groupby('oid').s.median(); out=[]; N={}
    for (fi,cc,qq),g in d.groupby(['field','ccdid','qid']):
        F=g.pivot_table(index='expid',columns='oid',values='mag'); t=g.groupby('expid').mjd.first(); own=[o for o in F if me[o]<1.5]; oth=[o for o in F if me[o]>5 and F[o].notna().mean()>.6]
        if not own or len(oth)<3 or F[own[0]].notna().sum()<25: continue
        D=F-F.median(); rms=D[oth].apply(mad); oth=[o for o in oth if rms[o]<2*rms.median()]; w=1/(rms[oth]**2+.004**2); c=(D[oth]*w).sum(axis=1)/(D[oth].notna()*w).sum(axis=1); q=D.sub(c,axis=0)[own+oth]; sp=q[oth].sub(q[oth].median()).abs().median(axis=1)*1.48; ok=(sp<.03)&(c.abs()<.25)
        for o in own+oth:
            z=q[o][ok].dropna(); z=z-z.median(); (out if o in own else N.setdefault(o,[])).append(pd.DataFrame(dict(mjd=t[z.index].values,m=z.values)))
    f=lambda L:pd.concat(L).sort_values('mjd') if L else None; return f(out),{o:f(v) for o,v in N.items()}
def bjd(m,n): t=Time(m,format='mjd',scale='utc',location=pal)+15/86400*__import__('astropy.units',fromlist=['d']).d; return (t.tdb+t.light_travel_time(SkyCoord(S[n][1],S[n][2],unit='deg'))).jd-2457000
def depth(tb,m,k,shift=0.):
    f=10**(-.4*m); x=(tb-k['T']-shift+k.P/2)%k.P-k.P/2; s=trap(x,1.,k.T14h/24,k.T12h/24,30/86400); A=np.c_[np.ones(len(s)),-s]; g=np.abs(f-np.median(f))<.12
    for _ in range(4): p,*_r=np.linalg.lstsq(A[g],f[g],rcond=None); r=f-A@p; sd=mad(r[g]); g=np.abs(r)<4*sd
    C=np.linalg.pinv(A[g].T@A[g]); return 100*p[1],100*C[1,1]**.5*r[g].std(),int((s[g]>.5).sum()),100*sd
for n in S:
    k=K.loc[n]; R={}
    for b in 'gri':
        try: z,N=series(n,b)
        except Exception as e: print(n,b,'no',repr(e)[:80]); continue
        if z is None: print(n,b,'no data'); continue
        t=bjd(z.mjd.values,n); d=depth(t,z.m.values,k); far=np.arange(.08,.92,.01); W=np.array([depth(t,z.m.values,k,u*k.P)[:3] for u in far]); W=W[W[:,2]>=max(3,d[2]*.4)]; Q=np.array([depth(bjd(v.mjd.values,n),v.m.values,k)[:3] for v in N.values() if len(v)>.5*len(z)])
        if len(Q)==0: Q=np.full((1,3),np.nan)
        if len(W)<3: W=np.full((3,3),np.nan)
        e=max(d[1],mad(W[:,0]) if len(W)>10 else 0); R[b]=(d[0],e); print('%s %s: %.2f+-%.2f %% (formal %.2f; %d images in the dip of %d; scatter %.2f %%) | wrong phases %.2f+-%.2f, max %.2f | %d neighbours %.2f+-%.2f, %.2f to %.2f'%(n,b,d[0],e,d[1],d[2],len(z),d[3],np.median(W[:,0]),mad(W[:,0]),W[:,0].max(),len(Q),np.median(Q[:,0]),mad(Q[:,0]),Q[:,0].min(),Q[:,0].max())); O.append((n,b,*d,e))
        if b in 'gr': x=((t-k['T']+k.P/2)%k.P-k.P/2)*24; pd.DataFrame(dict(h=x,f=100*(10**(-.4*z.m.values)-1))).query('abs(h)<4').round(3).to_csv(f'ztffold_{n}_{b}.csv',index=False)
    if 'g' in R and 'r' in R: a,c=R['g'],R['r']; e=np.hypot(a[1],c[1]); print('   green minus red %+.2f+-%.2f %% = %.1f sigma'%(a[0]-c[0],e,(a[0]-c[0])/e))
pd.DataFrame(O,columns='star band depth formal n_in scatter err'.split()).round(3).to_csv('ztf_depth.csv',index=False)
