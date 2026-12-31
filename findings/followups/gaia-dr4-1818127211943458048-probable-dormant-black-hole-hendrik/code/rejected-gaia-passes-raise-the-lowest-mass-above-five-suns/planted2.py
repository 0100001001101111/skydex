"""Planted orbits (from the Gaia-only answer) on Gaia passes + Pan-STARRS + ZTF: are period and mass found again?"""
import numpy as np
from multiprocessing import Pool
import orbit
from orbit import D,design,mass,ground
def job(a):
    k,q=a;r=np.random.default_rng(300+k);G=ground(3).copy();A=design(q[1],q[2],q[3],G);y=A[:,:9]@q[7:16];n=len(D);m=len(G)
    orbit.D=np.c_[D[:,:3],y[:n]+r.normal(size=n)*np.hypot(D[:,4],.08),D[:,4:]];G[:,1]=y[n:n+m]+r.normal(size=m)*G[:,2];G[:,3]=y[n+m:]+r.normal(size=m)*G[:,4]
    O=np.concatenate([orbit.one((900+1000*k+i,12000,.08,G,0)) for i in range(5)]);w=np.exp(O[:,0]-O[:,0].max());eff=w.sum()**2/(w*w).sum();i=r.choice(len(O),3000,p=w/w.sum());u=mass(O[i,5],O[i,1],O[i,6]);return (q[-1],*np.percentile(u,[2.5,50,97.5]),q[1],*np.percentile(O[i,1],[2.5,50,97.5]),eff)
if __name__=='__main__':
    Q=np.load('d/post_gaia.npy');Q=Q[np.random.default_rng(8).choice(len(Q),18,replace=False)]
    with Pool(9) as p:R=np.array(p.map(job,list(enumerate(Q)),chunksize=1))
    for r in R:print(' '.join('%.1f'%x for x in r))
    print('mass inside 95%%: %d, period inside 95%%: %d of %d; true P>11 but upper limit <11: %d'%(((R[:,0]>R[:,1])&(R[:,0]<R[:,3])).sum(),((R[:,4]>R[:,5])&(R[:,4]<R[:,7])).sum(),len(R),((R[:,4]>11)&(R[:,7]<11)).sum()));np.savetxt('planted_all.csv',R,fmt='%.2f',delimiter=',',header='true_mass,m_lo,m_med,m_hi,true_period,p_lo,p_med,p_hi,eff',comments='')
