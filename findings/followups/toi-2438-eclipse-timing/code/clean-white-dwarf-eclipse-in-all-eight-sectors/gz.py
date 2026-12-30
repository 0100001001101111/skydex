"""Gaia DR4 readings of both stars; ASAS-SN is too coarse for the pair, so not used"""
import requests
from concurrent.futures import ThreadPoolExecutor
def g(a):
    s,n=a
    for _ in range(3):
        try:
            x=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+s),timeout=90)
            if x.ok and len(x.content)>300: open(f'ep/g_{n}.csv','wb').write(x.content); return s,len(x.content)
        except Exception: pass
    return s,'failed'
if __name__=='__main__':
    with ThreadPoolExecutor(2) as p: print(list(p.map(g,[('4871521270570577152','4871'),('4871521270570577024','nb')])))
