"""TIC 28438952: is the two-peaked wave real? Each sector alone, other smoothing, timing of the wave, and random periods and timings"""
import numpy as np
from tide import *
k=K.loc['P2']
def full(D,knot,P=None,dt=0): 
    P=P or k.P; a=amp(D,P,k['T']+dt,0,knot); b=amp(D,P,k['T']+dt+P/8,0,knot); return a,b
def job(a):
    ap,knot,which=a; D=data('P2',ap); D=D if which=='both' else [D[0 if which=='56' else 1]]; A,Bb=full(D,knot); rng=np.random.default_rng(5); per=[p for p in np.concatenate([rng.uniform(.6,.94,60),rng.uniform(1.07,1.6,60)])*k.P]; W=np.array([[full(D,knot,p,rng.uniform(0,p))[j][0] for j in(0,1)] for p in per]).ravel(); return a,A,Bb,np.std(W),(W>=A[0]).mean()
if __name__=='__main__':
    J=[(ap,kn,w) for ap in(1.5,2.) for kn in(1.,2.,4.) for w in('56','83','both')]
    with Pool(9) as p:
        for a,A,Bb,sd,fr in p.map(job,J): print('circle %.1f, steps %.0f d, sector %s: tidal timing %+.0f, wrong timing %+.0f ppm; scatter at other periods %.0f; %.1f%% of 240 random waves as strong'%(*a,A[0],Bb[0],sd,100*fr))
