"""Infrared history 2010-2024 by half-year visit, against 14 unflagged objects of similar brightness within 12 arcmin"""
import glob,numpy as np,pandas as pd,astropy.io.ascii as A
def load(f):
    d=A.read(f,format='ipac').to_pandas(); d.columns=[c.replace('_ep','') for c in d.columns]; return d
def cur(p,q,b):
    d=pd.concat([load(p),load(q)]); d=d.dropna(subset=[b]); g=d.groupby(np.round((d.mjd-55300)/182.6).astype(int)); m=g[b].median(); return m[g.size()>=7]
def step(l): return l[l.index<4].mean()-l[l.index>4].mean()
for b in ('w1mpro','w2mpro'):
    L=[]
    for i in range(1,15):
        try: L.append(cur('na_%d.tbl'%i,'nn_%d.tbl'%i,b))
        except Exception as e: print('object',i,'no data')
    L=[l-l.median() for l in L if len(l)>=18]; M=pd.concat(L,axis=1).median(axis=1); s=[(l-M).std() for l in L]
    c=cur('aw.tbl','neo.tbl',b); r=c-c.median()-M
    print('%s: %d visits, scatter of the galaxy %.3f, largest %+.3f, 2010 minus 2014-2024 %+.3f | %d comparison objects: scatter %s, step rms %.3f'%(b[:2],len(r),r.std(),r[r.abs().idxmax()],step(r),len(L),np.round(np.sort(s),3),np.std([step(l-M) for l in L])))
    pd.DataFrame(dict(x=2010.29+r.index*.5,y=r.values)).round(4).to_csv('p_%s.csv'%b[:2],index=False)
    print('   from 2014 on: galaxy %.3f, comparison objects median %.3f'%(r[r.index>4].std(),np.median([(l-M)[lambda q:q.index>4].std() for l in L])))
