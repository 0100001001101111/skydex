# Gaia epoch photometry of the controls
import csv,os,time,requests,sys
from concurrent.futures import ThreadPoolExecutor
def go(s):
    f=f'gp/{s}.csv'
    for _ in range(3):
        if os.path.exists(f): return 0
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+s),timeout=40)
            if r.ok and r.text.startswith('solution_id'): open(f,'w').write(r.text); return 0
            if r.ok: return 1
        except Exception: pass
        time.sleep(1)
    return 1
with ThreadPoolExecutor(6) as p: print('missing',sum(p.map(go,[r['id'] for r in csv.DictReader(open('controls.csv'))])))
