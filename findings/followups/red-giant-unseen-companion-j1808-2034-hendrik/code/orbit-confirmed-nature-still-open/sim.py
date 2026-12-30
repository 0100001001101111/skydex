# artificial data: the best dark (or pair) model plus the real leftovers, shifted in time as one block so that slow noise stays. How much better does the pair fit?
import sys,copy,numpy as np
sys.argv=['weigh.py','dark','full']
import weigh as W
from scipy.optimize import minimize
from multiprocessing import Pool
B={}
for md in('dark','two'): C=np.load(f'w_{md}_full.npy'); B[md]=C[C[:,6].argmax(),:6]
def setm(md): W.mode=md; W.NC={'dark':0,'two':2}[md]
def model(md):
    setm(md); p=B[md]; F,*_=W.bands(p,('bp','g','rp')); H,*_=W.bands(p,('zg','zr','zr')); O={}
    f=lambda y,t,d:-2.5*np.log10(np.interp(((t-W.T0)/W.P+.5+d)%1,W.pg,np.r_[y,y[-2::-1]]))
    for j,b in enumerate(('bp','g','rp')): O[b]=f(F[j],W.L[b][0],p[4])
    for j,b in enumerate(('zg','zr')): O[b]=f(H[j],W.ZD[b][0],p[5])
    return O
L0,Z0=copy.deepcopy(W.L),copy.deepcopy(W.ZD); M={md:model(md) for md in B}
def best(md):
    setm(md); f=lambda p:(lambda v:-2*v if np.isfinite(v) else 1e9)(W.lp(p)[0]); x=B[md]; r=None
    for st in(1.,.4):
        S=np.vstack([x]+[x+d*st for d in np.diag([.15,-.03 if md=='two' else .03,.02,2.,.002,.002])]); S=np.clip(S,W.LO+1e-6,W.HI-1e-6); r=minimize(f,x,method='Nelder-Mead',options=dict(maxiter=230,initial_simplex=S)); x=r.x
    return r.fun
def job(a):
    truth,s=a; r=np.random.default_rng(max(s,0))
    if s>=0:
        for b in('bp','g','rp'): t,m,f=L0[b]; o=np.argsort(t); e=(m-M['two'][b])[o]; e-=np.median(e); n=np.empty_like(m); n[o]=np.roll(e,r.integers(5,len(m)-5)); W.L[b]=(t,M[truth][b]+n,f)
        for b in('zg','zr'):
            t,m,G,sc=Z0[b]; e=m-M['two'][b]; e=e-G@np.array([np.median(e[G[:,k]>0]) for k in range(G.shape[1])]); o=np.argsort(t); n=np.empty_like(m); n[o]=np.roll(e[o],r.integers(20,len(m)-20)); W.ZD[b]=(t,M[truth][b]+n,G,sc)
    d,t=best('dark'),best('two'); return truth,s,d-t
if __name__=='__main__':
    J=[('dark',-1)]+[('dark',s) for s in range(26)]+[('two',s) for s in range(9)]
    with Pool(9) as p: R=p.map(job,J,chunksize=1)
    print('real data: pair better by %.1f'%R[0][2]); 
    for k in('dark','two'): x=np.array([r[2] for r in R[1:] if r[0]==k]); print('truth',k,'n',len(x),'pair better by: median %.1f, range %.1f to %.1f'%(np.median(x),x.min(),x.max()),np.sort(x).round(0).tolist())
