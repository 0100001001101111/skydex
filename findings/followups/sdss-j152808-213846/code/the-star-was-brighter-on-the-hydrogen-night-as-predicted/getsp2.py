"""All well-exposed objects on the same spectrograph (any type), for the brightness test"""
import pandas as pd,requests,os
from concurrent.futures import ThreadPoolExecutor as T
J=[(r.plate,r.mjd,r.fiberid,str(r.run2d)) for p in(3949,2161) for r in pd.read_csv(f'all_{p}.csv').itertuples()]
def g(a):
    p,m,f,r=a; o=f'sp/{p}-{m}-{f:04d}.fits'; e=r.startswith('v5')
    if os.path.exists(o): return 1
    for _ in range(2):
        try:
            x=requests.get(f'https://data.sdss.org/sas/dr17/{"eboss" if e else "sdss"}/spectro/redux/{r}/spectra/{"full/" if e else ""}{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits',timeout=40)
            if x.ok: open(o,'wb').write(x.content); return 1
        except Exception: pass
with T(8) as p: R=list(p.map(g,J)); print(len(R),R.count(1))
