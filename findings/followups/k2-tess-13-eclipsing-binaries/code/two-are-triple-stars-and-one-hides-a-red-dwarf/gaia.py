"""Gaia DR4 single-pass photometry (G, BP, RP) and single-pass velocities of the 13 stars"""
import csv,os,requests
from concurrent.futures import ThreadPoolExecutor as TP
def f(a):
    e,i,k=a; o='gp/%s_%s'%(e,'phot.csv' if 'PHOT' in k else 'rv.csv')
    if os.path.exists(o): return
    try:
        q=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE=k,ID='Gaia DR4 '+i),timeout=95); print(e,k,q.status_code,len(q.content),q.headers.get('content-type'),flush=True)
        if q.status_code==200: open(o,'wb').write(q.content)
    except Exception as x: print(e,k,str(x)[:50],flush=True)
R=list(csv.DictReader(open('ent/catalog.csv')))
with TP(7) as ex: list(ex.map(f,[(r['epic'],r['gaia_dr3'],k) for k in('EPOCH_PARAMETERS_RVS_SINGLE','EPOCH_PHOTOMETRY') for r in R]))
