import json,os,requests
from load import cat
from concurrent.futures import ThreadPoolExecutor
N=['TIC 316447391.91','TIC 453624696.93','TOI-6078.01','TOI-4637.01','TOI-2144.01','TOI-6652.01','TOI-5495.91','TOI-2446.01','TOI-4322.01','TOI-5633.01','TIC 305518740.91','TIC 37235246.91','TOI-6078.02','TOI-2495.01','TIC 9569216.91','TIC 278538946.91','TOI-2142.01','TOI-4318.01','TOI-2514.01','TOI-6048.01','TOI-3899.01','TIC 154940895.91']
C={c['object_name']:c for c in cat()}; by={C[n]['tic']:d for n,d in json.load(open('obsall.json')).items()}; U=set()
for n in N:
    d=by[C[n]['tic']]; s1={x['sequence_number'] for x in d if x['provenance_name']=='SPOC' and x['t_exptime']==120}
    for x in d:
        if x['dataURL'] and ((x['provenance_name']=='SPOC' and x['t_exptime']==120) or (x['provenance_name']=='TESS-SPOC' and x['sequence_number'] not in s1 and x['sequence_number']<1000)) and x['dataURL'].endswith('lc.fits'): U.add(x['dataURL'])
open('n3.txt','w').write('\n'.join(N))
def go(u):
    f='sp/'+u.split('/')[-1]
    if not os.path.exists(f):
        r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=60)
        if r.ok: open(f,'wb').write(r.content)
with ThreadPoolExecutor(12) as p: list(p.map(go,U))
print(len(U))
