"""Does ASAS-SN show 1.2-2% dips of real planets? Known planets of the same brightness, compared with 6 stars near them. python known.py"""
import requests,subprocess,sys,time,io,os,numpy as np,pandas as pd
P=[('WASP-5',359.349,-41.2773,1.62842953,2454375.62510,2.37,1.23),('WASP-6',348.157,-22.674,3.36100239,2454425.02180,2.6,2.09)]
os.makedirs('kn',exist_ok=True)
def tap(ra,dec):
    o='kn/list_%.1f.csv'%ra
    if not os.path.exists(o): subprocess.run([sys.executable,'-I','tap.py',o,f"SELECT source_id,phot_g_mean_mag AS g,DISTANCE(POINT(ra,dec),POINT({ra},{dec})) AS s FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{dec},0.8)) AND phot_g_mean_mag BETWEEN 11 AND 12.9"],check=True)
    return pd.read_csv(o).sort_values('s').reset_index(drop=True)
def get(s):
    o=f'kn/{s}.csv'
    if not os.path.exists(o):
        t=time.time(); q=requests.get(f'https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20{s}/lc?format=csv',timeout=60); q.raise_for_status(); open(o,'w').write(q.text); time.sleep(max(0,2.3-(time.time()-t)))
    d=pd.read_csv(o,comment='#'); d=d[(d.detected==1)&(d.mag_err<.05)]; d['key']=d.camera.astype(str)+'_'+d.image_num.astype(str)+d.band; return d.drop_duplicates('key').set_index('key')
for nm,ra,dec,p,t0,dur,dep in P:
    n=tap(ra,dec); assert n.s[0]<.003,n.head(2); S=[get(int(s)) for s in n.source_id[:8]]; d=S[0]; c=(d.camera+d.band).values
    M=np.array([x.mag.reindex(d.index).values for x in S]); 
    for k in np.unique(c): M[:,c==k]-=np.nanmedian(M[:,c==k],axis=1)[:,None]
    r=1e3*(M[0]-np.nanmedian(M[1:],axis=0)); t=d.bjd.values; ok=np.isfinite(r)&(abs(r)<80); r,t=r[ok],t[ok]; v,i=np.unique(np.round(t*48),return_inverse=True); r=np.array([np.median(r[i==k]) for k in range(len(v))]); t=np.array([t[i==k].mean() for k in range(len(v))])
    def dp(x): h=((t-x+p/2)%p-p/2)*24; a=abs(h)<dur/2*.8; b=(abs(h)>dur*.6)&(abs(h)<dur*3); return r[a].mean()-r[b].mean(),r[a].std()/a.sum()**.5,a.sum()
    z=[dp(t0+p*f)[0] for f in np.linspace(.12,.88,60)]; a=dp(t0); print(nm,'G %.2f'%n.g[0],'known depth %.1f mmag (percent %.2f); ASAS-SN %.1f +- %.1f from %d visits; other phases: scatter %.1f, deepest %.1f'%(1085.7*-np.log(1-dep/100),dep,*a,np.std(z),max(z)))
