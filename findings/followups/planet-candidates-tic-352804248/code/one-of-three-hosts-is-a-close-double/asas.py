import csv,numpy as np
from ground import G,test,C,depth
from collections import defaultdict
def get(T):
    s=G[T][0]; R=csv.DictReader([l for l in open(f'd/asas_{s}.csv') if not l.startswith('#')]); g=defaultdict(list)
    for r in R:
        try: t,m,e=float(r['bjd']),float(r['mag']),float(r['mag_err'])
        except ValueError: continue
        if r['detected']!='1' or e>.06: continue
        g[r['camera'],r['field'],r['band']].append((t-2457000,m,e))
    o=[]
    for v in g.values():
        if len(v)<40: continue
        v=np.array(sorted(v)); m=v[:,1].copy(); f=np.empty(len(v))
        for i in range(len(v)):
            k=np.abs(v[:,0]-v[i,0])<30; k[np.abs(v[:,0]-v[i,0])<.6]=False
            f[i]=10**(-.4*(m[i]-(np.median(m[k]) if k.sum()>8 else np.median(m))))-1
        sd=1.4826*np.median(np.abs(f-np.median(f))); 
        # average pictures of one visit
        b=np.floor(v[:,0]*48).astype(int)
        for x in np.unique(b): j=b==x; q=f[j]; o.append((v[j,0].mean(),np.median(q),sd/np.sqrt(j.sum())))
    return np.array(o).T
if __name__=='__main__':
    for T in G: t,f,e=get(T); print(len(t),'visits',round(t.min()),round(t.max())); test('ASAS-SN',t,f,e,T)
