"""VHS photometry of the comparison white dwarfs"""
import pandas as pd,numpy as np,io,requests
from concurrent.futures import ThreadPoolExecutor as T
g=pd.read_csv('wdg.csv',dtype={'source_id':str}); s=g[(g.dec<1)&(g.g>14.5)].reset_index(drop=True)
def many(k):
    a=s.iloc[k]; cd=np.cos(np.radians(a.dec)); ra=a.ra-3*a.pmra/3.6e6/cd; de=a.dec-3*a.pmdec/3.6e6
    q=f"select RA2000,DEC2000,YAPERMAG3,JAPERMAG3,JAPERMAG3ERR,KSAPERMAG3,KSAPERMAG3ERR,PRIORSEC,FRAMESETID from safcat.VHS_CAT_V3 where RA2000 between {ra-.0008/cd:.6f} and {ra+.0008/cd:.6f} and DEC2000 between {de-.0008:.6f} and {de+.0008:.6f}"
    for _ in range(2):
        try:
            t=requests.post('https://archive.eso.org/tap_cat/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=40).text
            if t.startswith('RA2000'): return pd.read_csv(io.StringIO(t))
        except Exception: pass
    return None
with T(10) as p: X=list(p.map(many,range(len(s)))); print('failed',sum(x is None for x in X)); V=pd.concat([x for x in X if x is not None and len(x)])
V=V[(V.PRIORSEC==0)|(V.PRIORSEC==V.FRAMESETID)]; o=[]
for a in s.itertuples():
    cd=np.cos(np.radians(a.dec)); d=np.hypot((V.RA2000-a.ra+3*a.pmra/3.6e6/cd)*cd,V.DEC2000-a.dec+3*a.pmdec/3.6e6)*3600; i=d<3
    if i.sum()==1: r=V[i].iloc[0]; o.append(dict(source_id=a.source_id,sep=d.min(),y=r.YAPERMAG3,j=r.JAPERMAG3,ej=r.JAPERMAG3ERR,k=r.KSAPERMAG3,ek=r.KSAPERMAG3ERR))
o=pd.DataFrame(o); o.to_csv('wdv.csv',index=False); print(len(s),len(V),len(o),(o.k>0).sum())
