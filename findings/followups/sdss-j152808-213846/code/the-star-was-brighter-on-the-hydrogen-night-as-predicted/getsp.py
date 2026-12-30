"""SDSS spectra with all single exposures: the star, and hot or hydrogen-rich stars on the same plate"""
import pandas as pd,requests,os
from concurrent.futures import ThreadPoolExecutor as T
J=[]
for p in(3949,2161):
    d=pd.read_csv(f'st_{p}.csv'); k=d.subclass.fillna('').str.match(r'^(A|F|B|O|WD|CV|DA|DB|s)')|d.fiberid.isin([316 if p==3949 else 3]); d=d[k].sort_values('snMedian',ascending=False); J+=[(p,r.mjd,r.fiberid,str(r.run2d)) for r in d.head(140).itertuples()]
J+=[(3949,55650,316,'v5_13_2'),(2161,53878,3,'26')]
def g(a):
    p,m,f,r=a; o=f'sp/{p}-{m}-{f:04d}.fits'
    if os.path.exists(o): return 1
    b='eboss' if str(r).startswith('v5') else 'sdss'
    for _ in range(2):
        try:
            x=requests.get(f'https://data.sdss.org/sas/dr17/{b}/spectro/redux/{r}/spectra/full/{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits' if b=='eboss' else f'https://data.sdss.org/sas/dr17/{b}/spectro/redux/{r}/spectra/{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits',timeout=60)
            if x.ok: open(o,'wb').write(x.content); return 1
        except Exception: pass
    return (a,x.status_code)
with T(8) as p: R=list(p.map(g,sorted(set(J)))); print(len(R),[r for r in R if r!=1][:5])
