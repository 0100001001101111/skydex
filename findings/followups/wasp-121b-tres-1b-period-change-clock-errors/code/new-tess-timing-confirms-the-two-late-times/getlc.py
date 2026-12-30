"""Planet parameters (NASA Exoplanet Archive) and official TESS light curves (MAST) for the planets named in the entry"""
import json,requests,os,csv,io
from concurrent.futures import ThreadPoolExecutor as T
N=['WASP-121','WASP-68','WASP-72','HAT-P-16','HAT-P-25','HAT-P-29','HAT-P-35','HAT-P-38','TrES-1']
q="select pl_name,hostname,tic_id,ra,dec,pl_orbper,pl_tranmid,pl_ratror,pl_ratdor,pl_imppar,pl_trandur,pl_orbeccen,st_teff,sy_tmag from pscomppars where hostname in (%s)"%','.join("'%s'"%n for n in N)
r=requests.get('https://exoplanetarchive.ipac.caltech.edu/TAP/sync',params=dict(query=q,format='csv'),timeout=90).text; open('planets.csv','w').write(r); print(r)
P=[x for x in csv.DictReader(io.StringIO(r)) if x['pl_name'].endswith(' b')]
def ls(x):
    tic=x['tic_id'].split()[-1]
    q={"service":"Mast.Caom.Filtered","format":"json","pagesize":2000,"page":1,"params":{"columns":"*","filters":[{"paramName":"target_name","values":[tic]},{"paramName":"obs_collection","values":["TESS","HLSP"]}]}}
    d=requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(q)},timeout=100).json()['data']
    return x['hostname'],[(y['sequence_number'],y['provenance_name'],y['t_exptime'],y['dataURL']) for y in d if y['dataproduct_type']=='timeseries' and y['dataURL']]
with T(9) as p: L=dict(p.map(ls,P))
json.dump(L,open('list.json','w'))
J=[]
for k,v in L.items():
    print(k,{pn:sorted({(a[0]) for a in v if a[1]==pn}) for pn in {a[1] for a in v}})
    for pn in ('SPOC','TESS-SPOC'):
        for a in v:
            if a[1]==pn and 'lc.fits' in a[3] and 'fast' not in a[3]:
                o='lc/%s_%s_%s.fits'%(k,pn,a[0])
                if pn=='SPOC' or not any(b[1]=='SPOC' and b[0]==a[0] and b[3].endswith('s_lc.fits') for b in v): J.append((o,a[3]))
os.makedirs('lc',exist_ok=True)
def g(j):
    for _ in range(3):
        if os.path.exists(j[0]): return 1
        try:
            b=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':j[1]},timeout=60).content
            if b[:6]==b'SIMPLE': open(j[0],'wb').write(b)
        except Exception: pass
    return j
print(len(J))
with T(8) as p: print('failed',[r for r in p.map(g,J) if r!=1])
