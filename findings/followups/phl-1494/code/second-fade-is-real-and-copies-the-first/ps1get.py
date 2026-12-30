"""Pan-STARRS DR2 single detections of the star and of comparison stars within 6 arcmin -> ps1.csv"""
import requests,io,time,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
n=pd.read_csv('near.csv').sort_values('sep'); n=n[(n.sep<420)&(n.g.between(15.6,17.9))]; n=n[(n.sep<1)|(n.bp_rp<2.2)].head(32)
def g(r):
    for _ in range(3):
        try:
            y=-5.; x=requests.get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv',params=dict(ra=r.ra+r.pmra*y/3.6e6/np.cos(np.radians(r.dec)),dec=r.dec+r.pmdec*y/3.6e6,radius=0.0004,pagesize=3000),timeout=50); d=pd.read_csv(io.StringIO(x.text)); d['sid']=r.source_id; d['g']=r.g; return d
        except Exception as e: time.sleep(1.5)
with T(5) as p: L=[x for x in p.map(g,n.itertuples()) if x is not None and len(x)]
d=pd.concat(L); d.to_csv('ps1.csv',index=False); print(len(d),d.sid.nunique(),'of',len(n)); print(d.columns.tolist())
