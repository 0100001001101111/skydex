"""ASAS-SN Sky Patrol V3: the star, the 8 comparison stars of the entry, and two blue stars; documented CSV download, one at a time"""
import requests,time,os,pandas as pd
I=pd.read_csv('src/asassn_stars.csv').source_id.tolist()+[2273302382771505024,2276592430799302912,2274076297221555968]
for i in I:
    o=f'as/{i}.csv'
    if os.path.exists(o): continue
    for _ in range(3):
        r=requests.get(f'https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20{i}/lc',params={'format':'csv'},timeout=60)
        if r.ok: open(o,'wb').write(r.content); print(i,len(r.text.splitlines()),flush=True); break
        print(i,r.status_code,r.text[:200],r.headers.get('Retry-After')); time.sleep(min(30,int(r.headers.get('Retry-After') or 5)))
    time.sleep(2)
