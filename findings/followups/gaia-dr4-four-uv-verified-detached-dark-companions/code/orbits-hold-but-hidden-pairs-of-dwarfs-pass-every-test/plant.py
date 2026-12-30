"""Planted light: the four orbits rebuilt with a companion that gives 0% or 2% of the giant's light, Gaia's visit times and errors, fresh noise, same fit."""
import numpy as np
from multiprocessing import Pool
from joint import *
def one(a):
    s,L,k=a; H=np.load(f'chain_{s}.npy'); m=np.median(H,0); q=m[:10].copy(); rng=np.random.default_rng(100*k+int(L*1000)); F=Fit(s,'both'); P,e=np.exp(q[0]),q[1]; bias=G.tentative_parallax_bias[s]; w0=m[10]; m1=C.m1_msun[s]; a1=q[7]*P*365.25*86400*np.sqrt(1-e*e)/2/np.pi/np.sqrt(1-q[4]**2)/AU; f=a1**3/P**2; m2=solve(np.array([f]),m1)[0]; B=m2/(m1+m2); q[3]=a1*(w0-bias)*(1-L/(1+L)/B)
    F.d=dict(F.d); F.r=dict(F.r); F.d['y']=F.sky(q[None])[0]+F.X@np.array([0,0,w0,0,0])+rng.normal(size=len(F.d['y']))*np.hypot(F.d['s'],q[8]); F.r['v']=F.vel(q[None])[0]+rng.normal(size=len(F.r['v']))*np.hypot(F.r['s'],q[9])
    S=run(F,q,n=2500,W=40,seed=k); Q=S[:,:10]; P,e=np.exp(Q[:,0]),Q[:,1]; a1=Q[:,7]*P*365.25*86400*np.sqrt(1-e*e)/2/np.pi/np.sqrt(1-Q[:,4]**2)/AU; r=Q[:,3]/(F.plx(Q,rng)-bias)/a1; b=B*(1-r); lr=b/(1-b); return s,L,np.median(lr),lr.std()
if __name__=='__main__':
    J=[(s,L,k) for s in C.index for L in(0.,.02) for k in range(10)]
    with Pool(9) as p: R=p.map(one,J,chunksize=1)
    for s in C.index:
        for L in(0.,.02): x=np.array([r[2:] for r in R if r[0]==s and r[1]==L]); print(C.tyc[s],'planted %.3f returned %.4f +- %.4f (quoted error %.4f)'%(L,x[:,0].mean(),x[:,0].std(ddof=1),x[:,1].mean()),'would pass the entry limit (<=0.025): %d of %d'%((x[:,0]<=.025).sum(),len(x)))
