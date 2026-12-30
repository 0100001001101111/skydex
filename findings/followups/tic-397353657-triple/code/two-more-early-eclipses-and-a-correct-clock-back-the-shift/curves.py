"""Eclipse shift against the entry's straight clock (T = 2474.73, P = 2.76407272 d) for its three models, 2012 to 2027, minutes; from the entry's own code and best draws"""
import sys,os,json,numpy as np,pandas as pd
os.chdir('src'); sys.path.insert(0,'.')
import fit_triple as f
f.setup('.'); d=json.load(open('diagnostics.json')); n0=f.cycles.copy(); obs0=f.obs.copy(); err0=f.errt.copy(); y=(obs0-f.T-n0*f.P/2)*1440
X=np.c_[np.ones(len(n0)),n0,n0%2]; b=np.linalg.lstsq(X/err0[:,None],y/err0,rcond=None)[0]; k=n0<1000; b4=np.linalg.lstsq((X/err0[:,None])[k],(y/err0)[k],rcond=None)[0]
def run(p,N):
    f.cycles=N;f.sec=N%2;f.obs=f.T+N*f.P/2; o=(f.orbit(p)[1]-f.obs)*1440; f.setup('.'); return o
back=np.arange(0,-3900,-10); fwd=np.arange(0,1500,10); O=None
for grp in(back,fwd):
    q=dict(n=grp,btjd=f.T+grp*f.P/2,linear=b[0]+b[1]*grp,linear4=b4[0]+b4[1]*grp)
    for m in '01': p=np.array([d['modes'][m]['MAP'][v] for v in f.names]); q['mode'+m]=run(p,grp)
    q=pd.DataFrame(q); O=q if O is None else pd.concat([O,q])
O=O.drop_duplicates('n').sort_values('n'); O.round(4).to_csv('../curves.csv',index=False); print('linear',b,'four sectors',b4); print(O.iloc[::20].round(2).to_string(index=False))
