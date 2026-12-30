"""Prediction of the entry's own model (code and saved draws unchanged) for eclipses it did not use, also with a longer list for later tests"""
import os,sys,json,numpy as np,pandas as pd
from multiprocessing import Pool
os.chdir('src'); sys.path.insert(0,'.')
import fit_triple as f
f.setup('.'); d=json.load(open('diagnostics.json')); N=np.arange(-2,140); N0=(f.cycles.copy(),f.sec.copy(),f.obs.copy(),f.errt.copy())
def run(p):
    f.cycles=N.astype(float).astype(int); f.sec=N%2; f.obs=np.zeros(len(N))
    try: return f.orbit(np.asarray(p,float))[1:]
    except Exception: return None
if __name__=='__main__':
    print({k:v.keys() if isinstance(v,dict) else type(v) for k,v in d.items()} if len(d)<9 else list(d)); n=N0[0]; X=np.c_[np.ones(len(n)),n//2,N0[1]]; y=N0[2]; b=np.linalg.lstsq(X,y,rcond=None)[0]; lin=np.c_[np.ones(len(N)),N//2,N%2]@b
    c=pd.concat([pd.read_csv(q) for q in('draws0.csv','draws1.csv')]); best=c.sort_values('logp').iloc[-1]; q=c.sample(240,random_state=1)
    with Pool(9) as p: R=p.map(run,[best[f.names].values]+[r[f.names].values for _,r in q.iterrows()],chunksize=8)
    M=np.array([r[0] for r in R if r is not None]); S=np.array([r[1] for r in R if r is not None]); print(M.shape,'best logp',best.logp)
    lo,md,hi=np.percentile(M[1:],[2.5,50,97.5],0); ref=f.T+(N//2)*f.P+(N%2)*f.phase*f.P; O=pd.DataFrame(dict(halfcycle=N,ref=ref,linear=(lin-ref)*1440,best=(M[0]-ref)*1440,lo=(lo-ref)*1440,med=(md-ref)*1440,hi=(hi-ref)*1440,sep=S[0])); O.round(5).to_csv('../predict.csv',index=False)
    j=np.isin(N,n); print('check on the used ones: rms %.3f min'%np.std((M[0][j]-N0[2][np.argsort(n)] if (np.diff(n)>0).all() else 0)*1440))
