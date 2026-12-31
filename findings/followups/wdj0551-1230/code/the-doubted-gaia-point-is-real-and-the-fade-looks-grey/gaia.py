"""Gaia DR4 single-pass photometry: the white dwarf and comparison stars"""
import sys,os,requests
from concurrent.futures import ThreadPoolExecutor as TP
os.makedirs('gp',exist_ok=True)
def f(i):
    o='gp/%s.csv'%i
    if os.path.exists(o): return
    try:
        q=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+i),timeout=95); print(i,q.status_code,len(q.content),flush=True)
        if q.status_code==200 and len(q.content)>1500: open(o,'wb').write(q.content)
    except Exception as x: print(i,str(x)[:50],flush=True)
with TP(7) as ex: list(ex.map(f,sys.argv[1:]))
