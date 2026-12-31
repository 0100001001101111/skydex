"""Error ranges by redrawing nights in blocks of 30 days, and fits that leave out one survey. python3 boot.py 26996"""
import sys,numpy as np,geo as g
from scipy.optimize import least_squares
from multiprocessing import Pool
N=g.N; NB=108
def fit(k,law,p,fixper=False):
    lo=np.full(len(p),-np.inf); hi=np.full(len(p),np.inf); lo[2:4]=np.log(.02); hi[2:4]=np.log(.4); lo[4]=-3; hi[4]=2; lo[5:7]=-.3; hi[5:7]=.3
    def res(q): return np.r_[(g.y-g.model(q,law,g.t,g.s))[k]/g.er[k],(np.exp(q[2]-q[3])>3)*1.,q[6]/.1,q[4],1e-3*q]
    x=np.r_[.02,1e-5,.1,.1,.2,.02,.03,np.full(g.n0,.003),[.05,.1,.1][:len(p)-7-g.n0]]
    return least_squares(res,np.clip(p,lo+1e-6,hi-1e-6),bounds=(lo,hi),x_scale=x,loss='soft_l1',f_scale=2.5,max_nfev=60)
def win(q,law):
    T=np.arange(-7000,22000,20.); ci=g.tilt(q[7+g.n0:],law,T); sm=np.exp(q[2])+np.exp(q[3]); j=np.argmin(np.abs(ci)); k=np.abs(ci)<sm; a=j
    while a>0 and k[a]: a-=1
    b=j
    while b<len(T)-1 and k[b]: b+=1
    return 1995.8+T[a]/365.25,1995.8+T[b]/365.25,1995.8+T[j]/365.25
def one(a):
    s,law=a; r=np.random.default_rng(s); b=np.floor(g.t/30).astype(int); u=np.unique(b); w={x:np.flatnonzero(b==x) for x in u}; k=np.concatenate([w[x] for x in r.choice(u,len(u))])
    st=np.load(f'd/geo_{N}_{law}.npy'); st=st[s%5,1:]; f=fit(k,law,st+r.normal(0,1,len(st))*np.r_[0,0,.1,.1,.2,0,.01,np.zeros(g.n0),[.03]*(len(st)-7-g.n0)]); q=f.x; c=q[7+g.n0:]
    rate=abs(c[1])/3652.5*365.25*57.296; return np.r_[win(q,law),np.exp(q[2:5]),np.hypot(q[5],q[6]),q[1],rate]
if __name__=='__main__':
    with Pool(9) as p:
        for law in ('lin','quad'):
            R=np.array(p.map(one,[(i,law) for i in range(NB)],chunksize=2)); print(N,law); 
            for j,nm in enumerate(('first eclipse','last eclipse','deepest','r1','r2','light2/1','ecc','period','deg per year')): print('  %-14s %.6g (%.6g to %.6g)'%(nm,np.median(R[:,j]),*np.percentile(R[:,j],[2.5,97.5])))
