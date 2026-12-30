"""Official 2-minute light curves of the star"""
import json,requests,os
from concurrent.futures import ThreadPoolExecutor as T
if not os.path.exists('spoc.json'):
    q={"service":"Mast.Caom.Filtered","format":"json","pagesize":2000,"page":1,"params":{"columns":"*","filters":[{"paramName":"target_name","values":["120317595"]},{"paramName":"obs_collection","values":["TESS"]}]}}
    d=requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(q)},timeout=90).json()['data']; json.dump([(x['sequence_number'],x['provenance_name'],x['t_exptime'],x['dataURL']) for x in d if x['dataproduct_type']=='timeseries' and x['provenance_name']=='SPOC' and x['dataURL']],open('spoc.json','w'))
def g(l):
    o=f'lc2/S{l[0]}.fits'
    for _ in range(3):
        if os.path.exists(o): return 1
        try:
            b=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':l[3]},timeout=60).content
            if b[:6]==b'SIMPLE': open(o,'wb').write(b)
        except Exception: pass
    return l
with T(8) as p: print([r for r in p.map(g,[l for l in json.load(open('spoc.json')) if l[3].endswith('s_lc.fits')]) if r!=1])
