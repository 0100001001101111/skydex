"""Cutouts (9 arcmin) of every ZTF science image of the star of field 301 from autumn 2023 on"""
import pandas as pd,requests,os,time
from concurrent.futures import ThreadPoolExecutor as T
d=pd.read_csv('sci.csv'); d=d[(d.obsjd>2460170.5)&(d.field==301)&(d.seeing<2.9)]; os.makedirs('im',exist_ok=True)
def name(r,k): f=str(r.filefracday); return f"{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_o_q{int(r.qid)}_{k}.fits"
def get(a):
    r,k=a; n=name(r,k); o='im/'+n.split('/')[-1]
    if os.path.exists(o): return 1
    for _ in range(3):
        try:
            x=requests.get('https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/'+n+'?center=48.950407,-16.755791&size=540arcsec&gzip=false',timeout=30)
            if x.ok and x.content[:6]==b'SIMPLE': open(o,'wb').write(x.content); return 1
        except Exception: pass
        time.sleep(2)
    return 0
if __name__=='__main__':
    J=[(r,k) for k in("sciimg",) for r in d.itertuples()]; print(len(d))
    with T(4) as p: R=list(p.map(get,J)); print(sum(R),'of',len(J))
