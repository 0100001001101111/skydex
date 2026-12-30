"""Gaia DR4 epoch photometry and ZTF light curves (IRSA) of the three stars"""
import requests,csv
from concurrent.futures import ThreadPoolExecutor
ids=[r for r in csv.DictReader(open('src/catalog.csv'))]
def g(r):
    s=r[list(r)[0]]
    for _ in range(3):
        try:
            x=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+s),timeout=90)
            if x.ok and len(x.content)>300: open(f'ep/g_{s[:4]}.csv','wb').write(x.content); return s,len(x.content)
        except Exception as e: pass
    return s,'failed'
POS={'9893':None,'5185':(42.173416,-4.518082),'1854':None}
def z(r):
    s=r[list(r)[0]]; ra=[float(r[k]) for k in r if k.lower().startswith('ra')][0]; de=[float(r[k]) for k in r if k.lower().startswith('dec')][0]
    x=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS=f'CIRCLE {ra} {de} 0.0006',FORMAT='csv'),timeout=100); open(f'ep/z_{s[:4]}.csv','wb').write(x.content); return s,x.text.count('\n')
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p: a=[p.submit(f,r) for r in ids for f in (g,z)]; [print(b.result()) for b in a]
