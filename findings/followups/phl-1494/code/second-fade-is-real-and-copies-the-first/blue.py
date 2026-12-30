"""Other blue stars of the field and the stars nearest to PHL 1494 in ZTF's own light curves: change from the 2024-25 season to August-October 2025, and from 2021-24 to 2018-19"""
import requests,io,time,os,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
b=pd.read_csv('blue.csv'); n=pd.read_csv('near.csv').sort_values('sep'); n=n[(n.g<17.9)].head(10); L=pd.concat([b.assign(kind='blue'),n.assign(kind='near')]).drop_duplicates('source_id',keep='last')
def g(r):
    for _ in range(3):
        try:
            x=pd.read_csv(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params={'POS':f'CIRCLE {r.ra} {r.dec} 0.0004','FORMAT':'csv'},timeout=40).text)); x['sid']=r.source_id; return x
        except Exception: time.sleep(1.5)
if __name__=='__main__':
    if not os.path.exists('bluelc.csv'):
        with T(3) as p: X=[x for x in p.map(g,L.itertuples()) if x is not None and len(x)]
        pd.concat(X)[['sid','oid','mjd','mag','catflags','filtercode','field','ccdid','qid','chi','sharp']].to_csv('bluelc.csv',index=False)
    d=pd.read_csv('bluelc.csv'); d=d[d.catflags==0]; I=L.set_index('source_id'); o=[]; e=lambda v:1.25*v.std()/len(v)**.5
    for (s,f,c),x in d[d.filtercode.isin(['zg','zr'])].groupby(['sid','field','filtercode']):
        A=x[(x.mjd>60480)&(x.mjd<60740)]; F=x[x.mjd>60880]; Q=x[(x.mjd>59200)&(x.mjd<60480)]; Z=x[x.mjd<58560]; r=I.loc[s]
        if len(A)<6 or len(F)<5: continue
        o.append((r.kind,s,f,c,x.ccdid.iloc[0],x.qid.iloc[0],r.g,r.bp_rp,F.mag.median()-A.mag.median(),np.hypot(e(F.mag),e(A.mag)),F.chi.median()/A.chi.median(),Z.mag.median()-Q.mag.median() if len(Z)>5 else np.nan))
    o=pd.DataFrame(o,columns='kind sid field band ccd q g colour change2025 err chi_ratio change2018'.split()); o.to_csv('bluesum.csv',index=False); print(o.sort_values(['kind','band','change2025']).round(3).to_string())
