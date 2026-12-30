"""Average ZTF brightness (DR24) of all stars of magnitude 12.5 to 16.7 within about 1.1 degrees of the lead"""
import requests,numpy as np,os,time; os.makedirs('zo',exist_ok=True)
from concurrent.futures import ThreadPoolExecutor as T
r0,d0=349.28252,56.46751; s=1000/3600; G=[(r0+(x+.5*(j%2))*s/np.cos(np.radians(d0)),d0+j*s*.866) for j in range(-5,6) for x in range(-5,6) if np.hypot((x+.5*(j%2))*s,j*s*.866)<1.12]
def g(a):
    i,(r,d)=a; o=f'zo/{i}.tbl'
    for _ in range(3):
        if os.path.exists(o): return 1
        try:
            t=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query',params=dict(catalog='ztf_objects_dr24',spatial='cone',objstr='%.5f %.5f'%(r,d),radius=599,radunits='arcsec',outfmt=1,selcols='oid,ra,dec,fid,field,ngoodobsrel,medianmag',constraints='ngoodobsrel>40 and medianmag between 12.5 and 16.7'),timeout=60).text
            if t[0]=='\\': open(o,'w').write(t); return 1
        except Exception as e: pass
        time.sleep(1)
    return 0
with T(6) as p: print(sum(p.map(g,enumerate(G))),'of',len(G))
