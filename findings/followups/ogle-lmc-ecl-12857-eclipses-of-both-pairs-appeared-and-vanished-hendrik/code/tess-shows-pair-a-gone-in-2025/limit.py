"""Chance level (residuals shuffled inside each block) and planted circular orbits. Delays: opposite sense, size from the masses."""
import numpy as np,sys
import orbit as O,timing as T
from multiprocessing import Pool
k=O.blk>=0; t,y,blk=O.t[k],O.y[k],O.blk[k]; ref=np.char.startswith(O.b0[k],'ogle')&(t>T.S['ref'][0])&(t<T.S['ref'][1]); L,c,r,w,DA,DB,A,B,u=O.prep(t,y,blk,ref)
F=np.arange(1/3000,1/12,1/12000/2)
def shuf(rng): z=r.copy(); 
def null(seed):
    g=np.random.default_rng(seed); z=r.copy()
    for i in u: q=np.flatnonzero(blk==i); z[q]=r[g.permutation(q)]
    R=np.array(O.scan((L,z,w,DA,DB,t,F))); return R[:,0].max(),R[:,1].max(),R[:,3].max()
def plant(a):
    seed,P,K=a; g=np.random.default_rng(seed); z=r.copy()
    for i in u: q=np.flatnonzero(blk==i); z[q]=r[g.permutation(q)]
    x=2*np.pi*(t/P+g.random()); z=z+K/1440*np.cos(x)*(DA-DB); f=1/P+np.arange(-3,4)/12000/3; f=f[f>0]; R=np.array(O.scan((L,z,w,DA,DB,t,f))); return R[:,3].max()
def size(P,M): return .5*(M*(P/365.25)**2)**(1/3)*8.317    # minutes, equal pairs, seen edge-on
if __name__=='__main__':
    with Pool(9) as p:
        Z=np.array(p.map(null,range(150),chunksize=4)); print(T.N,'highest gain in 150 shuffled sets, median / 95%% / max: both free %.1f %.1f %.1f; A only %.1f %.1f %.1f; opposite %.1f %.1f %.1f'%tuple(v for j in range(3) for v in (np.median(Z[:,j]),np.percentile(Z[:,j],95),Z[:,j].max())))
        S=np.load(f'scan_{T.N}.npy'); real=[S[:,j].max() for j in (1,2,4)]; print(' real',np.round(real,1),'shuffled sets as high:',[(Z[:,j]>=real[j]).sum() for j in range(3)]); th=np.percentile(Z[:,2],99)
        for P in (30,50,75,100,150,217,300,450,700,1000,1500,2500):
            o=None
            for K in (2,3,4,5,6,8,10,13,17,22,30):
                f=np.mean(np.array(p.map(plant,[(s,P,K) for s in range(60)],chunksize=4))>th)
                if f>=.95: o=K; break
            q=S[np.abs(S[:,0]-1/P)<1/6000]; print('  P %4d d: found in 95%% from %s min; expected size (total mass 8, 16, 40 Suns) %s min; highest real gain near it %.1f'%(P,o,[round(size(P,m),1) for m in (8,16,40)],q[:,4].max() if len(q) else np.nan))
