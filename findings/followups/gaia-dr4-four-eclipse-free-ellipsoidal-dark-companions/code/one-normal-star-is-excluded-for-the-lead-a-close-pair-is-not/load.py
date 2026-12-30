"""load.py: unpack the four bulk files into small arrays (10 nm bins)"""
import csv,gzip,sys,re,numpy as np
from multiprocessing import Pool
csv.field_size_limit(10**9)
def go(k):
    I=[];F=[];E=[]
    with gzip.open(f'bulk_{k}.csv.gz','rt') as h:
        R=csv.reader(l for l in h if l[0]!='#'); H=next(R); a,b,c=H.index('source_id'),H.index('flux'),H.index('flux_error')
        num=lambda s:np.fromstring(s.strip('"()[]{}'),sep=',',dtype=float)
        for r in R:
            f,e=num(r[b]),num(r[c])
            if len(f)!=343: continue
            I.append(int(r[a])); F.append(f[:340].reshape(68,5).mean(1)); E.append(np.sqrt((e[:340].reshape(68,5)**2).mean(1)))
    np.savez(f'xp_{k}.npz',id=np.array(I),f=np.array(F),e=np.array(E)); return k,len(I)
w=336+2*np.arange(340).reshape(68,5).mean(1)
if __name__=='__main__':
    with Pool(4) as p: print(p.map(go,'ABCD'))
