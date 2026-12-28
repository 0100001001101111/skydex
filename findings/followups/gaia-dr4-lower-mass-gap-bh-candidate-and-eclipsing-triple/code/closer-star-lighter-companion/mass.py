"""Companion mass of 5388401961667825408 with and without the parallax correction: chi2 curve, ranges, and chances."""
from gap import *
import sys
MS=np.r_[np.arange(1.0,4.01,.1),4.4,5,6,7,8]
def job(a):
    M1,z,xm=a;d=load('gap');d['zp']=z;c,q=fit(d,M1,grid('gap',np.random.default_rng(1)),nf=60);q=noise(d,q,M1);c,q=fit(d,M1,st(q));C=[];q1=q
    for M in MS:x=fit(d,M1,[q,q1]+st(q)[1:],M2=M);C.append(x[0]);q1=x[1]
    return a,np.array(C)-min(c,min(C)),q[6],np.exp(q[0])*365.25,solve(q,d,M1)[2][4]+z,q[1]
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(m,z,0) for m in(1.15,1.30,1.444,1.68,2.454) for z in(0.,.061)]
    with Pool(9) as p:R=p.map(job,J,chunksize=1)
    for (M1,z,_),C,m,Pd,w,e in R:
        g=np.arange(1,8,.005);c=np.interp(g,MS,C);L=np.exp(-c/2);L/=L.sum();F=np.cumsum(L);i=np.interp([.05,.16,.5,.84,.95],F,g)
        print(f"giant {M1:.2f}, correction {z:.3f}: best {m:.2f} suns, P {Pd:.0f} d, distance {1000/w:.0f} pc | median {i[2]:.2f}, 16-84% {i[1]:.2f}-{i[3]:.2f}, 5-95% {i[0]:.2f}-{i[4]:.2f}; chance above 2.5: {L[g>2.5].sum():.2f}, above 3: {L[g>3].sum():.3f}; chi2 at 2.9: {np.interp(2.9,MS,C):.1f}",flush=True)
        if M1==1.444:open(f"points_mass_{'raw' if z==0 else 'corr'}.csv",'w').write('mass,chi2\n'+''.join(f'{a:.2f},{b:.2f}\n' for a,b in zip(MS,C) if b<40 and a<=5))
