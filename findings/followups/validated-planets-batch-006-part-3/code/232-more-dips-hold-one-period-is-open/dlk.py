# K2 (EVEREST, K2SFF, mission) and Kepler light curves of the EPIC and KOI planets
import json,re,requests,os
from load import cat
from concurrent.futures import ThreadPoolExecutor
S={}
for c in cat():
    m=re.search(r'EPIC (\d+)',c['object_name']) 
    if m: S['ktwo'+m[1]]=c['object_name']
    elif c['object_name'].startswith('KOI'): S['kplr%09d'%int(re.search(r'KIC (\d+)',c['identifiers'])[1])]=c['object_name']
def q(a):
    r={'service':'Mast.Caom.Filtered','format':'json','pagesize':500,'params':{'columns':'obs_id,obsid,provenance_name,sequence_number,dataURL,t_exptime,target_name','filters':[{'paramName':'target_name','values':[a,'EPIC '+a[4:],a[4:],'KIC '+a[4:].lstrip('0')]},{'paramName':'dataproduct_type','values':['timeseries']}]}}
    for _ in range(3):
        try: return a,requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(r)},timeout=40).json()['data']
        except Exception: pass
    return a,None
with ThreadPoolExecutor(8) as p: R=dict(p.map(q,S))
json.dump({S[a]:d for a,d in R.items()},open('obsk.json','w'))
U=[x['dataURL'] for d in R.values() for x in d or [] if x['dataURL'] and x['provenance_name'] in('EVEREST','K2SFF','K2','Kepler') and x['dataURL'].endswith('.fits') and 'slc' not in x['dataURL']]
from collections import Counter; print(len(S),Counter(x['provenance_name'] for d in R.values() for x in d or []),len(U),'missing',[S[a] for a,d in R.items() if not d]); print([x['dataURL'] for x in list(R.values())[0]][:8])
def go(u):
    f='k2/'+u.split('/')[-1]
    if os.path.exists(f): return 0
    for _ in range(3):
        try:
            r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=60)
            if r.ok: open(f,'wb').write(r.content); return 0
        except Exception: pass
    return 1
with ThreadPoolExecutor(6) as p: print('failed',sum(p.map(go,U)))
