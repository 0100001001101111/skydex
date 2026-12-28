"""cmp.py <n> <mode>: best fit with a dark companion, a main-sequence companion or a free one, extra waves allowed. Many simplex starts over tilt and companion size."""
import sys;n,mode=sys.argv[1:3];x=sys.argv[3:];sys.argv=['con.py',n,mode]+[z for z in x if z[0]!='-']+['--wave']+[z for z in x if z[0]=='-']
import con as C,numpy as np
from scipy.optimize import minimize
f=lambda p:min(-2*C.lp(p)[0],1e9) if np.isfinite(C.lp(p)[0]) else 1e9
f=lambda p:(lambda v:-2*v if np.isfinite(v) else 1e9)(C.lp(p)[0])
rng=np.random.default_rng(0);S=[]
for inc in((60,75,85) if '--save' in x else (40,50,60,70,77,83,87)):
    best=(1e9,None)
    for _ in range(60):
        p=np.r_[rng.uniform(.3,2.4),np.radians(inc),rng.uniform(.6,.95),np.exp(rng.uniform(np.log(.011),np.log(.12))),rng.uniform(-2,1.5)*np.ones(3),0,0,C.L.K];v=f(p)
        if v<best[0]:best=(v,p)
    if best[1] is None:continue
    r=minimize(f,best[1],method='Nelder-Mead',options=dict(maxiter=900,adaptive=True));S.append((r.fun,inc,tuple(r.x)))
S.sort();r=minimize(f,np.array(S[0][2]),method='Nelder-Mead',options=dict(maxiter=1500,adaptive=True));v=C.lp(r.x);p=r.x
if '--save' in x:np.save(f'par_{n}_{mode}.npy',p)
print(C.L.i,mode,'chi2 %.1f'%r.fun,'points',sum(len(a[0]) for a in C.L.GA),'by start tilt',{i:round(c,1) for c,i,_ in sorted(S,key=lambda s:s[1])},'| M1 %.2f M2 %.2f a %.1f R1 %.1f R2 %.2f shares %.3f %.3f %.3f'%v[1:],'| tilt %.1f fill %.3f'%(np.degrees(p[1]),p[2]))
