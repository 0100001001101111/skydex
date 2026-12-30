import json,os,requests
from load import cat
from concurrent.futures import ThreadPoolExecutor
N=['TOI-1655.01','TOI-2289.91','TOI-5504.91','TOI-4322.01','TIC 70123637.91','TIC 149927512.91','TIC 316447391.91']
C={c['object_name']:c for c in cat()}; by={C[n]['tic']:d for n,d in json.load(open('obsall.json')).items()}
U=[x['dataURL'] for n in N for x in by[C[n]['tic']] if x['dataURL'] and x['provenance_name'] in('SPOC','TESS-SPOC') and x['t_exptime']>=120 and x['dataURL'].endswith('lc.fits') and not(x['provenance_name']=='TESS-SPOC' and any(z['provenance_name']=='SPOC' and z['t_exptime']==120 and z['sequence_number']==x['sequence_number'] for z in by[C[n]['tic']])) and x['sequence_number']<1000]
def go(u):
    f='sp/'+u.split('/')[-1]
    if not os.path.exists(f):
        r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=60)
        if r.ok: open(f,'wb').write(r.content)
with ThreadPoolExecutor(10) as p: list(p.map(go,U))
print(len(U))
