"""Lists the TESS light curves of both stars at MAST"""
import json,requests,sys
for tic in ('200659405','233297754'):
    q={"service":"Mast.Caom.Filtered","format":"json","params":{"columns":"obs_collection,provenance_name,sequence_number,t_exptime,dataURL","filters":[{"paramName":"target_name","values":[tic]},{"paramName":"dataproduct_type","values":["timeseries"]}]}}
    d=requests.post("https://mast.stsci.edu/api/v0/invoke",data={"request":json.dumps(q)},timeout=90).json()['data']
    for r in sorted(d,key=lambda r:(str(r['provenance_name']),r['sequence_number'] or 0)): 
        if r['dataURL'] and r['dataURL'].endswith('.fits') and r['provenance_name'] in('SPOC','TESS-SPOC','QLP') and 'fast' not in r['dataURL']: print(tic,r['provenance_name'],r['sequence_number'],r['t_exptime'],r['dataURL'])
