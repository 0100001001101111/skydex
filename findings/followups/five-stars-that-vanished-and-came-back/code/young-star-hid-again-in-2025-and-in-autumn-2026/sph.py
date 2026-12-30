"""SPHEREx cutouts (3 arcmin) around the young star, all exposures, those of April and May 2025 first"""
import pandas as pd,os,requests,time,warnings
from concurrent.futures import ThreadPoolExecutor as T
warnings.filterwarnings('ignore'); d=pd.concat([pd.read_csv(f'sia_{c}.csv',index_col=False) for c in('spherex_dr1','spherex_qr3')]); d=d[(d.dataproduct_type=='image')].drop_duplicates('access_url')
os.makedirs('sp',exist_ok=True); n={}
for r in d.sort_values('t_min').itertuples(): n.setdefault('_'.join(r.access_url.split('/')[-1].split('_')[1:5]),r.access_url)
def g(k):
    f='sp/'+k+'.fits'
    if os.path.exists(f): return 1
    for a in range(3):
        try:
            x=requests.get(n[k]+'?center=296.58119,24.51309&size=0.05deg',timeout=40)
            if x.content[:6]==b'SIMPLE': open(f,'wb').write(x.content); return 1
        except Exception: pass
        time.sleep(1)
    return 0
print(len(n),flush=True); print(sum(T(3).map(g,n)))
