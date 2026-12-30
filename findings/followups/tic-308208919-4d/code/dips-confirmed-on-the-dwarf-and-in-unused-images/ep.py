"""Gaia DR4 epoch photometry for the dwarf and similar red dwarfs, 5 stars per call"""
import requests,csv,glob,os
from concurrent.futures import ThreadPoolExecutor
ids=['5005495662901486976','5005495727326322816']+[r['source_id'] for f in sorted(glob.glob('peers?.csv')) for r in csv.DictReader(open(f)) if r['source_id']!='5005495662901486976']
os.makedirs('ep',exist_ok=True); G=[ids[i:i+5] for i in range(0,len(ids),5)]
def go(k):
    if os.path.exists(f'ep/{k}.zip'): return k,'have'
    for _ in range(3):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID=','.join('Gaia DR4 '+s for s in G[k])),timeout=150)
            if r.ok and len(r.content)>300: open(f'ep/{k}.zip','wb').write(r.content); return k,len(r.content),r.content[:30]
        except Exception as e: x=repr(e)[:60]
    return k,'failed'
with ThreadPoolExecutor(4) as p: [print(x,flush=True) for x in p.map(go,range(len(G)))]
