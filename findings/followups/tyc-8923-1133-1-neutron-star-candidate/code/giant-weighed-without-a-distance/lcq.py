"""lcget.py TIC...: TESS light curves (QLP and SPOC long cadence) from MAST into t/"""
import requests,json,os,sys
from concurrent.futures import ThreadPoolExecutor
def q(svc,p):return requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(dict(service=svc,params=p,format='json',pagesize=900))},timeout=60).json()['data']
def one(tic):
    o=q('Mast.Caom.Filtered',dict(columns='obsid,obs_id,provenance_name,sequence_number,t_exptime,target_name',filters=[dict(paramName='target_name',values=[tic]),dict(paramName='dataproduct_type',values=['timeseries'])]))
    if not o:return tic,[]
    ps=q('Mast.Caom.Products',dict(obsid=','.join(str(r['obsid']) for r in o)));L=[p for p in ps if p['productFilename'].endswith(('_lc.fits','_llc.fits')) and 'fast' not in p['productFilename'] and ('hlsp_qlp' in p['productFilename'] or 'tess-spoc' in p['productFilename'])]
    return tic,L
def g(p):
    f='t/'+p['productFilename']
    if not os.path.exists(f):
        c=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params=dict(uri=p['dataURI']),timeout=60).content
        open(f,'wb').write(c)
    return os.path.getsize(f)
with ThreadPoolExecutor(8) as t:
    for tic,L in t.map(one,sys.argv[1:]):print(tic,len(L),'files',round(sum(t.map(g,L))/1e6,1),'MB',flush=True)
