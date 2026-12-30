"""Cutouts (5.5 arcmin) of every ZTF science image of the star of three periods, best image per night and colour"""
import pandas as pd,requests,os,time
from concurrent.futures import ThreadPoolExecutor as T
d=pd.read_csv('sci.csv'); m=d.obsjd-2400000.5; d=d[(d.field==867)&(d.seeing<3.2)&(d.filtercode!='zi')&(((m>58190)&(m<58500))|((m>59060)&(m<59400))|((m>60440)&(m<61100)))]; d['n']=(d.obsjd-2400000.5).astype(int); d=d.sort_values('seeing').drop_duplicates(['n','filtercode']).sort_values('obsjd'); os.makedirs('im',exist_ok=True)
def name(r,k): f=str(r.filefracday); return f"{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_o_q{int(r.qid)}_{k}.fits"
def get(a):
    r,k=a; n=name(r,k); o='im/'+n.split('/')[-1]
    if os.path.exists(o): return 1
    for _ in range(3):
        try:
            x=requests.get('https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/'+n+'?center=319.219453,73.844526&size=330arcsec&gzip=false',timeout=30)
            if x.ok and x.content[:6]==b'SIMPLE': open(o,'wb').write(x.content); return 1
        except Exception: pass
        time.sleep(2)
    return 0
if __name__=='__main__':
    J=[(r,k) for k in("sciimg",) for r in d.itertuples()]; print(len(d))
    with T(4) as p: R=list(p.map(get,J)); print(sum(R),'of',len(J))
