"""Gaia DR4 single-visit positions and velocities of the four stars"""
import requests,sys,os,io,zipfile
from concurrent.futures import ThreadPoolExecutor
S='6322657060506575872 2235815598973332224 2138396115678221440 896314014879563648'.split()
def get(a):
    s,t=a; o=f'ep/{t}.{s}.csv'
    if os.path.exists(o): return 'have'
    for _ in range(3):
        try:
            x=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE=t,ID='Gaia DR4 '+s),timeout=80); c=x.content
            if x.ok and len(c)>200:
                if c[:2]==b'PK': z=zipfile.ZipFile(io.BytesIO(c)); c=z.read(z.namelist()[0])
                open(o,'wb').write(c); return len(c)
            e=(x.status_code,c[:100])
        except Exception as q: e=repr(q)[:80]
    return s,t,e
J=[(s,t) for t in ('EPOCH_ASTROMETRY','EPOCH_PARAMETERS_RVS_SINGLE','MEAN_SPECTRUM_RVS','EPOCH_SPECTRUM_RVS') for s in S]
with ThreadPoolExecutor(6) as p: print(list(p.map(get,J)))
