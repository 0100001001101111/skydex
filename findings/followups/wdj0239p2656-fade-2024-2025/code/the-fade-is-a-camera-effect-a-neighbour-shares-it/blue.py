"""Other very blue stars of the same field: do ZTF's catalogue brightness and fit quality change in the same months?  -> bluelc.csv"""
import requests,io,time,os,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
b=pd.read_csv('blue.csv').drop_duplicates('source_id')
def g(r):
    for _ in range(3):
        try:
            x=pd.read_csv(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params={'POS':f'CIRCLE {r.ra} {r.dec} 0.0004','FORMAT':'csv'},timeout=40).text)); x['sid']=r.source_id; return x
        except Exception: time.sleep(1)
if __name__=='__main__':
    if not os.path.exists('bluelc.csv'):
        with T(4) as p: L=[x for x in p.map(g,b.itertuples()) if x is not None and len(x)]
        pd.concat(L)[['sid','oid','mjd','mag','magerr','catflags','filtercode','field','ccdid','qid','chi','sharp']].to_csv('bluelc.csv',index=False)
    d=pd.read_csv('bluelc.csv'); d=d[d.catflags==0]; o=[]
    for (s,f,c),x in d[d.filtercode.isin(['zg','zr'])].groupby(['sid','field','filtercode']):
        A=x[(x.mjd>60480)&(x.mjd<60614)]; F=x[(x.mjd>60614)&(x.mjd<60700)]; Z=x[(x.mjd>60890)]
        if len(A)<6 or len(F)<6: continue
        r=b.set_index('source_id').loc[s]; e=lambda v:1.25*v.std()/len(v)**.5; o.append((s,f,c,x.ccdid.iloc[0],x.qid.iloc[0],r.g,r.bp_rp,F.mag.median()-A.mag.median(),np.hypot(e(F.mag),e(A.mag)),A.chi.median(),F.chi.median(),F.sharp.median()-A.sharp.median(),(Z.mag.median()-A.mag.median()) if len(Z)>4 else np.nan))
    o=pd.DataFrame(o,columns='sid field band ccd q g colour change err chi_before chi_fade dsharp after'.split()); o.to_csv('bluesum.csv',index=False); print(o.sort_values(['band','change']).round(3).to_string())
