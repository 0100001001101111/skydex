"""ZTF r cutouts (4 arcmin): all images of the young star in Vulpecula of 2019 and from September 2024 on, every third of the rest; for the other four stars 60 images inside the gap and 40 outside"""
import pandas as pd,numpy as np,requests,os,time,sys
from concurrent.futures import ThreadPoolExecutor as T
GAP=dict(VulG=(2021.2,2022.4),Per=(2022.25,2023.35),CMa=(2019.4,2019.85),And=(2021.0,2021.8)); P={l.split()[0]:l.split()[1:] for l in open('stars.txt')}; os.makedirs('im',exist_ok=True)
def sel(n):
    d=pd.read_csv(f'sci_{n}.csv'); d=d[(d.infobits<33554432)&(d.seeing<3.5)&(d.filtercode=='zr')&(d.maglimit>20)]; d=d.assign(y=2018+(d.obsjd-2458119.5)/365.25).sort_values('obsjd'); th=lambda q,k:q.iloc[np.unique(np.linspace(0,len(q)-1,min(k,len(q))).astype(int))]
    if n=='VulY': a=(d.y>=2019)&(d.y<2020)|(d.y>2024.67); return pd.concat([d[a],d[~a].iloc[::3]])
    a,b=GAP[n]; o=(d.y<a-.7)|(d.y>b+.8); return pd.concat([th(d[(d.y>a)&(d.y<b)],60),th(d[o],40)])
def name(r): f=str(r.filefracday); return f"{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_o_q{int(r.qid)}_sciimg.fits"
def get(a):
    s,n=a; o=f"im/{s}_"+n.split('/')[-1]
    if os.path.exists(o): return 1
    for _ in range(3):
        try:
            x=requests.get('https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/'+n+f'?center={P[s][0]},{P[s][1]}&size=240arcsec&gzip=false',timeout=30)
            if x.ok and x.content[:6]==b'SIMPLE': open(o,'wb').write(x.content); return 1
        except Exception: pass
        time.sleep(2)
    return 0
J=[(s,name(r)) for s in('VulY','CMa','VulG','Per','And') for r in sel(s).itertuples()]
for s in P: print(s,sum(j[0]==s for j in J),flush=True)
with T(4) as p: R=list(p.map(get,J)); print(sum(R),'of',len(J))
