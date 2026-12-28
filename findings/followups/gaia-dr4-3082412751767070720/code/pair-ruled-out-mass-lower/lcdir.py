"""lcdir.py TIC...: TESS QLP light curves straight from the MAST file server (the product search was down). Tries every sector."""
import requests,os,sys
from concurrent.futures import ThreadPoolExecutor
def g(a):
    tic,s=a;t='%016d'%int(tic);f=f'hlsp_qlp_tess_ffi_s{s:04d}-{t}_tess_v01_llc.fits'
    if os.path.exists('t/'+f):return a,200
    for _ in range(2):
        try:
            r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params=dict(uri=f'mast:HLSP/qlp/s{s:04d}/{t[:4]}/{t[4:8]}/{t[8:12]}/{t[12:]}/{f}'),timeout=25)
            if r.status_code==200 and r.content[:6]==b'SIMPLE':open('t/'+f,'wb').write(r.content)
            return a,r.status_code
        except Exception as e:x=type(e).__name__
    return a,x
with ThreadPoolExecutor(24) as p:R=list(p.map(g,[(t,s) for t in sys.argv[1:] for s in range(1,102)]))
for t in sys.argv[1:]:print(t,'sectors',[a[1] for a,c in R if a[0]==t and c==200],'errors',{str(c):sum(1 for a,d in R if a[0]==t and d==c) for c in {c for _,c in R}})
