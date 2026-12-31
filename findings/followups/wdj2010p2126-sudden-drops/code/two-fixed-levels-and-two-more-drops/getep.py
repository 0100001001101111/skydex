"""Gaia DR4 epoch photometry of the star and its 120 nearest neighbours of G 17.9-18.9 (nb.csv) -> ep/"""
import requests,os,time,pandas as pd
from concurrent.futures import ThreadPoolExecutor as T
os.makedirs('ep',exist_ok=True); L=[1829649475346614400]+pd.read_csv('nb.csv').query('17.9<phot_g_mean_mag<18.9 and sep>1').sort_values('sep').source_id.head(120).tolist()
def g(s):
    o=f'ep/{s}.bin'
    if os.path.exists(o): return 1
    for _ in range(3):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID=f'Gaia DR4 {s}'),timeout=40)
            if r.ok and len(r.content)>500: open(o,'wb').write(r.content); return 1
        except Exception: pass
        time.sleep(1)
    return 0
with T(16) as p: print(sum(p.map(g,L)),'of',len(L))
