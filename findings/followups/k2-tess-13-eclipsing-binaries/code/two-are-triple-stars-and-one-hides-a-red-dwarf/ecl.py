"""Eclipses of the 13 stars in ASAS-SN and ZTF at the entry's period and date, unchanged. Each camera or ZTF field gets its own zero point and slow drift."""
import csv,os,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor as PE
C={r['epic']:r for r in csv.DictReader(open('ent/catalog.csv'))}; W={r['epic']:float(r['width_guess_h'])/24 for r in csv.DictReader(open('ent/targets.csv'))}
def lc(e):
    d=pd.read_csv('as/%s.csv'%e,comment='#',low_memory=False); d=d[(d.detected==1)&(d.mag_err<.1)]; o=[pd.DataFrame(dict(t=d.bjd,m=d.mag,e=d.mag_err,c=d.camera.astype(str)+d.field.astype(str)+d.band,b='A'+d.band))]
    from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
    P=EarthLocation.from_geodetic(-116.86,33.36,1700); s=SkyCoord(float(C[e]['ra_deg']),float(C[e]['dec_deg']),unit='deg')
    for b in 'gr':
        f='zt/%s_%s.csv'%(e,b)
        if os.path.exists(f):
            z=pd.read_csv(f); z=z[z.catflags==0]
            if len(z)>30: t=Time(z.hjd,format='jd',scale='utc'); o.append(pd.DataFrame(dict(t=np.asarray(z.hjd)+69.2/86400,m=z.mag,e=z.magerr,c='Z'+b+z.oid.astype(str),b='Z'+b)))
    d=pd.concat(o,ignore_index=True); out=[]
    for c,q in d.groupby('c'):
        if len(q)<40: continue
        q=q.sort_values('t').copy(); t=q.t.values; m=q.m.values-q.m.median(); s=np.empty(len(t)); a=np.searchsorted(t,t-45); z=np.searchsorted(t,t+45)
        for i in range(len(t)): w=m[a[i]:z[i]]; s[i]=np.median(w) if len(w)>10 else np.nan
        q['r']=m-s; q=q[np.isfinite(q.r)]; sg=1.4826*np.median(abs(q.r)); q['s']=np.maximum(q.e,sg); q=q[(q.r>-4*sg)&(q.r<.6)]; out.append(q)
    return pd.concat(out,ignore_index=True)
def dep(d,T,P,w):
    x=((d.t-T)/P+.5)%1*P-P/2; i=(abs(x)<w*.3).values
    if i.sum()<4: return np.nan,np.nan,0,0
    r,s=d.r.values[i],d.s.values[i]; k=1/s**2; m=np.average(r,weights=k); 
    for _ in range(5): h=k*np.minimum(1,2*s/np.maximum(abs(r-m),1e-9)); m=np.average(r,weights=h)
    return m,k.sum()**-.5,i.sum(),len(np.unique(np.round((d.t.values[i]-T)/P)))
def one(e):
    d=lc(e); d.to_csv('n_%s.csv'%e,index=False); P,T=float(C[e]['period_d']),float(C[e]['main_eclipse_bjd_tdb']); w=W[e]; o=[]
    for name,q in [('ASAS-SN',d[d.b.str[0]=='A']),('ZTF',d[d.b.str[0]=='Z'])]:
        if len(q)<50: continue
        a=dep(q,T,P,w); p2=float(C[e]['second_eclipse_phase']); s2=dep(q,T+p2*P,P,w); ph=np.arange(w/P*1.2,1-w/P*1.2,w/P/3); ph=ph[abs(ph-p2)>w/P*1.2]; c=np.array([dep(q,T+x*P,P,w)[0] for x in ph]); c=c[np.isfinite(c)]
        odd=dep(q,T,2*P,w); ev=dep(q,T+P,2*P,w); o.append((e,name,len(q),*a,c.std(),c.max(),(a[0]-np.mean(c))/c.std(),s2[0],s2[0]/c.std(),odd[0],ev[0],np.hypot(odd[1],ev[1])))
    return o
if __name__=='__main__':
    with PE(9) as ex: X=[x for r in ex.map(one,C) for x in r]
    d=pd.DataFrame(X,columns='epic data n depth err n_in cycles ctl_rms ctl_max sigma second sec_sigma odd even oe_err'.split()); d['k2']=[float(C[e]['depth_k2_pct'])/100 for e in d.epic]; d['tess']=[float(C[e]['depth_tess_pct'])/100 for e in d.epic]; d['tess2']=[float(C[e]['second_depth_tess_pct'])/100 for e in d.epic]; d.to_csv('ecl.csv',index=False); pd.set_option('display.width',250); print(d.round(4).to_string(index=False))
