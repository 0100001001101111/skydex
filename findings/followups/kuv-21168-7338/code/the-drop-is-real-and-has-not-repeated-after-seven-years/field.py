"""ZTF's own light curves: the star, its nearest neighbours and the blue stars of the field, in five windows"""
import requests,io,time,os,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
S=2274129833990167680; b=pd.read_csv('blue.csv'); n=pd.read_csv('near.csv').sort_values('sep'); n=n[(n.g<17)&(n.g>13.3)].head(16); L=pd.concat([b.assign(kind='blue'),n.assign(kind='near')]).drop_duplicates('source_id',keep='last')
W=dict(before=(58190,58312),drop=(58313,58450),y2019=(58600,59000),dip=(59180,59250),around=((59100,59165),(59262,59330)),y2021=(59370,59500),base=(59700,60700),repeat=(60700,61060))
def g(r):
    for _ in range(3):
        try: x=pd.read_csv(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params={'POS':f'CIRCLE {r.ra} {r.dec} 0.0004','FORMAT':'csv'},timeout=40).text)); x['sid']=r.source_id; return x
        except Exception: time.sleep(1.5)
def win(t,w): return (t>w[0])&(t<w[1]) if not isinstance(w[0],tuple) else win(t,w[0])|win(t,w[1])
if __name__=='__main__':
    if not os.path.exists('fieldlc.csv'):
        with T(3) as p: X=[x for x in p.map(g,L.itertuples()) if x is not None and len(x)]
        pd.concat(X)[['sid','oid','mjd','mag','catflags','filtercode','field','ccdid','qid','chi']].to_csv('fieldlc.csv',index=False)
    d=pd.read_csv('fieldlc.csv'); d=d[(d.catflags==0)&d.filtercode.isin(['zg','zr'])]; I=L.set_index('source_id'); o=[]
    for (s,f,c),x in d.groupby(['sid','field','filtercode']):
        md=lambda k:x[win(x.mjd,W[k])].mag; A=lambda k,j:(md(k).median()-md(j).median(),1.25*np.hypot(md(k).std()/max(len(md(k)),1)**.5,md(j).std()/max(len(md(j)),1)**.5)) if min(len(md(k)),len(md(j)))>4 else (np.nan,np.nan)
        r=I.loc[s]; o.append((('STAR' if s==S else r.kind),s,f,c,r.g,r.bp_rp,*A('drop','before'),*A('dip','around'),*A('repeat','base')))
    o=pd.DataFrame(o,columns='kind sid field band g colour drop e1 dip e2 repeat e3'.split()); o.to_csv('fieldsum.csv',index=False); print(o.sort_values(['band','kind','g']).round(3).to_string())
