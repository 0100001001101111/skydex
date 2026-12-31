"""Best fit of all data for fixed ranges of the period (denser grid in each range)."""
import numpy as np
from multiprocessing import Pool
from orbit import *
def job(a):
    lo,hi,seed=a;r=np.random.default_rng(seed);G=ground(3);w=np.r_[1/np.hypot(D[:,4],.08),1/G[:,2],1/G[:,4]];y=np.r_[D[:,3],G[:,1],G[:,3]];b=(1e9,)
    def f(P,e,m0):
        A=design(P,e,m0,G)*w[:,None];N=A.T@A+np.eye(A.shape[1])*1e-9;p=np.linalg.solve(N,A.T@(y*w));z=y*w-A@p;return z@z
    for k in range(5000):
        if k<2500: q=(r.uniform(lo,hi),r.uniform(0,.93),r.uniform(0,2*np.pi))
        else: q=(np.clip(b[1]+r.normal()*.03*(hi-lo),lo,hi),np.clip(b[2]+r.normal()*.02,0,.95),b[3]+r.normal()*.05)
        c=f(*q)
        if c<b[0]:b=(c,*q)
    return b
if __name__=='__main__':
    B=[(4,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,13),(13,15),(15,20),(20,30),(30,60)]
    with Pool(9) as p:R=p.map(job,[(*b,s) for b in B for s in(1,2)],chunksize=1)
    o=[]
    for i,b in enumerate(B): m=min(R[2*i],R[2*i+1]);o.append((*b,*m[:3]));print('P %d-%d: chi2 %.1f at P %.2f e %.2f'%(*b,*m[:3]))
    np.savetxt('longp.csv',o,fmt='%.3f',delimiter=',',header='p_lo,p_hi,chi2,period,ecc',comments='')
