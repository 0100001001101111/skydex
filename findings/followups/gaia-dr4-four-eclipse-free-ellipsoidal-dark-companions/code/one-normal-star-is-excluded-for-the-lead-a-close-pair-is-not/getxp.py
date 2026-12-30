"""Published Gaia DR3 spectra of the control giants, one per request, three at a time (the service is slow)"""
import io,time,requests,pandas as pd,numpy as np,os
from concurrent.futures import ThreadPoolExecutor as T
os.makedirs('ellx',exist_ok=True)
def g(s):
    o=f'ellx/{s}.csv'
    for _ in range(3):
        if os.path.exists(o): return 1
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID=f'Gaia DR3 {s}',RETRIEVAL_TYPE='XP_SAMPLED',FORMAT='csv'),timeout=90)
            if r.ok and len(r.content)>20000: open(o,'wb').write(r.content); print(s,flush=True); return 1
        except Exception as e: print(repr(e)[:60],flush=True)
        time.sleep(3)
    return 0
if __name__=='__main__':
    with T(3) as p: print(sum(p.map(g,pd.read_csv('ell.csv').source_id)),'done')
