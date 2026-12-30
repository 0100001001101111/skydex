# visit-by-visit Gaia DR4 data of the four stars
import requests,os
from concurrent.futures import ThreadPoolExecutor
N={'SS406':'4253473896214500096','LS1324':'5308928058635868928','TYC6558':'5698288559376329728','TYC9028':'5873978594694452864'}
T=['EPOCH_SPECTRUM_RVS','EPOCH_PARAMETERS_RVS_SINGLE','EPOCH_PHOTOMETRY']
def go(a):
    s,t=a; f=f'ep/{t}.{s}'
    if os.path.exists(f): return
    for _ in range(3):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE=t,ID='Gaia DR4 '+s),timeout=150)
            if r.ok and len(r.content)>300: open(f,'wb').write(r.content); return s,t,len(r.content)
        except Exception as e: x=repr(e)[:60]
    return s,t,'failed'
if __name__=='__main__':
    with ThreadPoolExecutor(4) as p: [print(x,flush=True) for x in p.map(go,[(s,t) for t in T for s in N.values()])]
