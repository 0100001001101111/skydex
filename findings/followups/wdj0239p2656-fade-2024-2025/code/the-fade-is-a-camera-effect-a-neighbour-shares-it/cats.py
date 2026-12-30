"""ZTF's own star list (PSF fit) of the whole chip quarter for every field-605 image from mid-2024 on with good seeing"""
import cut,requests,os,time,sys
from concurrent.futures import ThreadPoolExecutor as T
os.makedirs('cat',exist_ok=True); d=cut.d; d=d[(d.field==605)&(d.seeing<3.2)&(d.filtercode!='zi')]; m=d.obsjd-2400000.5
import pandas as pd
d=pd.concat([d[(m>60614)&(m<60750)],d[(m>60540)&(m<60614)].iloc[::2],d[m>60870].iloc[::4]]); d=d.drop_duplicates('filefracday')
def get(r):
    n=cut.name(r,'psfcat'); o='cat/'+n.split('/')[-1]
    if os.path.exists(o): return 1
    for _ in range(4):
        try:
            x=requests.get('https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/'+n,timeout=40)
            if x.ok and x.content[:6]==b'SIMPLE': open(o,'wb').write(x.content); return 1
        except Exception: pass
        time.sleep(2)
    return 0
if __name__=='__main__':
    with T(3) as p: print(sum(p.map(get,list(d.itertuples()))),'of',len(d))
