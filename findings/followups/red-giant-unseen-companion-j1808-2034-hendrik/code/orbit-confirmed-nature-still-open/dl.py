# all single-visit data of the star from the Gaia DR4 archive
import requests,io,zipfile,sys
from concurrent.futures import ThreadPoolExecutor
S='4094164247651404928'; T=['EPOCH_SPECTRUM_RVS','EPOCH_PARAMETERS_RVS_SINGLE','EPOCH_PHOTOMETRY','MEAN_SPECTRUM_XP','EPOCH_SPECTRUM_XP']
def go(t):
    try:
        r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE=t,ID='Gaia DR4 '+S),timeout=80); b=r.content
        if r.ok and b: open(f'ep/{t}.{S}','wb').write(b)
        return t,r.status_code,len(b),b[:150]
    except Exception as e: return t,repr(e)[:150]
with ThreadPoolExecutor(6) as p: [print(x) for x in p.map(go,T)]
