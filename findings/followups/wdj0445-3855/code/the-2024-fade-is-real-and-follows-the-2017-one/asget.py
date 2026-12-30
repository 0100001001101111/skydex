"""ASAS-SN Sky Patrol V3: the star, the entry's comparison stars, and hot stars nearby; documented CSV download, one at a time"""
import requests,time,os,pandas as pd
c=pd.read_csv('src/asassn_stars.csv').source_id.tolist(); h=pd.read_csv('hot.csv'); h=h[(h.g.between(15,17))&(h.bp_rp<-.05)].sort_values('sep').source_id.tolist()
os.makedirs('as',exist_ok=True); miss=set(open('as/missing.txt').read().split()) if os.path.exists('as/missing.txt') else set()
for i in dict.fromkeys(c+h):
    o=f'as/{i}.csv'
    if os.path.exists(o) or str(i) in miss: continue
    for _ in range(3):
        r=requests.get(f'https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20{i}/lc',params={'format':'csv'},timeout=60)
        if r.ok: open(o,'wb').write(r.content); print(i,len(r.text.splitlines()),flush=True); break
        if r.status_code==404: open('as/missing.txt','a').write(f'{i}\n'); print(i,'not in V3'); break
        time.sleep(min(30,int(r.headers.get('Retry-After') or 5)))
    time.sleep(1)
