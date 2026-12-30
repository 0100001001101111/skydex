"""Gaia DR4 epoch astrometry of the star and of 60 neighbours of the same brightness"""
import requests,csv,io,zipfile,os
from concurrent.futures import ThreadPoolExecutor
S='2147347308558810496'; R=sorted(csv.DictReader(open('near.csv')),key=lambda r:float(r['sep'])); N=[r['source_id'] for r in R if r['source_id']!=S][:80]
def get(ids):
    if os.path.exists('ep/'+ids[0]+'.csv'): return 1
    for _ in range(3):
        try:
            x=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_ASTROMETRY',ID=','.join('Gaia DR4 '+i for i in ids)),timeout=150)
            if x.ok and len(x.content)>300:
                if len(ids)==1 and x.content[:2]!=b'PK': open('ep/'+ids[0]+'.csv','wb').write(x.content); return 1
                z=zipfile.ZipFile(io.BytesIO(x.content)); [open('ep/'+''.join(c for c in n if c.isdigit() or c=='_').split('_')[-1]+'.csv','wb').write(z.read(n)) for n in z.namelist()]; return len(z.namelist())
        except Exception as e: err=repr(e)[:80]
    return 'failed'
if __name__=='__main__':
    os.makedirs('ep',exist_ok=True); J=[[S]]+[N[i:i+1] for i in range(0,60,1)]
    with ThreadPoolExecutor(6) as p: print(list(p.map(get,J)))
