# cutouts (whole images) of the VLASS quick look images of every epoch, CADC cutout service
import json,requests,os
from cadc import P
from concurrent.futures import ThreadPoolExecutor
R=json.load(open('cadc.json')); J=[]
for k,L in R.items():
    for l in L:
        d=l['obs_publisher_did']
        if d.endswith('quicklook'): J.append((k,d))
def go(a):
    k,d=a; ep=d.split('?')[1][5:8]; f=f'im1/{k}_{ep}.fits'
    if os.path.exists(f): return k,ep,'have'
    try:
        t=requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/datalink',params={'ID':d},timeout=40).text; import re; u=[x for x in set(re.findall(r'value="((?:nrao|cadc):VLASS/[^"]*fits)"',t)) if 'rms' not in x and 'tt0' in x]
        if not u: return k,ep,'no image',re.findall(r'[a-z]+:VLASS/[^"<]*',t)[:4]
        r=requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync',params={'ID':u[0],'CIRCLE':'%f %f 0.75'%P[k]},timeout=280)
        if r.ok and r.content[:6]==b'SIMPLE': open(f,'wb').write(r.content); return k,ep,len(r.content)
        return k,ep,r.status_code,r.text[:100]
    except Exception as e: return k,ep,repr(e)[:80]
if __name__=='__main__':
    with ThreadPoolExecutor(8) as p: [print(x,flush=True) for x in p.map(go,J)]
