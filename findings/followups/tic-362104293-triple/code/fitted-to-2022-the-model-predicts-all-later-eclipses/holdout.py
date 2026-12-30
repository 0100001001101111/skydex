"""Forecast test with the entry's own model code: only eclipses up to 2022 (cycle < 100) and the Gaia positions are used; the 16 later eclipses are predicted"""
import os,sys,numpy as np,pandas as pd,time
from multiprocessing import Pool
os.chdir('src'); sys.path.insert(0,'.')
import fit_triple as f,emcee
f.setup('.'); full=(f.cycles.copy(),f.sec.copy(),f.obs.copy(),f.errt.copy(),f.depth.copy(),f.de.copy(),f.groups.copy()); k=full[0]<100
def cut():
    f.cycles,f.sec,f.obs,f.errt,f.depth,f.de,f.groups=[a[k] for a in full]; f.sector=np.unique(f.groups,return_inverse=True)[1]
cut()
def lp(p):
    try: return f.posterior(p)
    except Exception: return -np.inf
def pred(p):
    f.cycles,f.sec=full[0],full[1]; f.obs=np.zeros(len(full[0]))
    try: m=f.orbit(p)[1]
    except Exception: m=None
    cut(); return m
if __name__=='__main__':
    B=float(sys.argv[1]); c=pd.concat([pd.read_csv('initial_draws%d.csv'%i) for i in(0,)]+[pd.read_csv(q) for q in('draws0.csv','draws1.csv')]); c=pd.concat([pd.read_csv('draws0.csv'),pd.read_csv('draws1.csv')]); rng=np.random.default_rng(4); x=c[f.names].values; mu,sd=x.mean(0),x.std(0); N=60; p0=[]
    while len(p0)<N:
        q=x[rng.integers(len(x))]+rng.normal(size=len(mu))*sd*.5           # started wider than the published draws
        if np.isfinite(lp(q)): p0.append(q)
    t=time.time(); out=[]; 
    with Pool(9) as P:
        S=emcee.EnsembleSampler(N,len(mu),lp,pool=P,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); st=np.array(p0)
        for _ in S.sample(st,iterations=200000):
            if time.time()-t>B: break
        ch=S.get_chain(); L=S.get_log_prob(); n=len(ch); print('steps',n,'acceptance %.2f'%S.acceptance_fraction.mean(),'median log posterior by quarter',[round(np.median(L[i*n//4:(i+1)*n//4]),1) for i in range(4)]); h=ch[n//2:]; print('outer period by quarter',[np.round(np.percentile(ch[i*n//4:(i+1)*n//4,:,4],[16,50,84])).tolist() for i in range(4)])
        d=h[::max(1,len(h)//10)].reshape(-1,len(mu)); M=[m for m in P.map(pred,list(d)) if m is not None]
    M=(np.array(M)-full[2])*1440; e=pd.read_csv('events.csv'); q=np.percentile(-M,[2.5,16,50,84,97.5],0); j=~k; O=pd.DataFrame(dict(halfcycle=full[0][j],sector=full[6][j],seen_minus_forecast=q[2][j],lo=q[0][j],hi=q[4][j],clock=e.linear_oc_min.values[j])); X=np.c_[np.ones(k.sum()),full[0][k]//2,full[1][k]]; b=np.linalg.lstsq(X,full[2][k],rcond=None)[0]; O['old_clock']=(full[2][j]-np.c_[np.ones(j.sum()),full[0][j]//2,full[1][j]]@b)*1440; O.round(2).to_csv('../holdout.csv',index=False); print(O.round(2).to_string(index=False)); print('draws',len(M),'rms of median forecast %.2f min, steady clock of the same years %.2f; inside 95%%: %d of %d'%((O.seen_minus_forecast**2).mean()**.5,(O.old_clock**2).mean()**.5,((O.lo<0)&(O.hi>0)).sum(),len(O)))
    r=M; print('typical single draw: rms %.2f min (68%%: %.2f to %.2f)'%tuple(np.percentile((M[:,j]**2).mean(1)**.5,[50,16,84])))
