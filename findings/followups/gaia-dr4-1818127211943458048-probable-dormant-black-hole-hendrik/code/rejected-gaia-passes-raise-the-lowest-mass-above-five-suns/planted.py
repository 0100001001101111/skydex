"""Planted orbits on the star's own passes: light companions (<3 Suns, drawn from the least constrained fit) and heavy ones. usage: planted.py light|heavy"""
import sys,numpy as np
from multiprocessing import Pool
import orbit
from orbit import D,design,mass
def job(a):
    k,q=a;r=np.random.default_rng(100+k);G=np.zeros((0,6));y=design(q[1],q[2],q[3],G)@q[7:16]+r.normal(size=len(D))*np.hypot(D[:,4],.08)
    orbit.D=np.c_[D[:,:3],y,D[:,4:]]
    O=np.concatenate([orbit.one((900+1000*k+i,9000,.08,G,0)) for i in range(4)]);w=np.exp(O[:,0]-O[:,0].max());eff=w.sum()**2/(w*w).sum();i=r.choice(len(O),3000,p=w/w.sum());m=mass(O[i,5],O[i,1],O[i,6]);return (q[-1],q[1],*np.percentile(m,[2.5,50,97.5]),(m<3).mean(),eff)
if __name__=='__main__':
    kind=sys.argv[1];r=np.random.default_rng(5)
    if kind=='light': Q=np.load('d/post_agisno.npy');Q=Q[Q[:,-1]<3]
    else: Q=np.load('d/post_gaia.npy')
    Q=Q[r.choice(len(Q),18,replace=False)]
    with Pool(9) as p:R=np.array(p.map(job,list(enumerate(Q)),chunksize=1))
    print(kind,'true mass, period, 2.5%, median, 97.5%, share<3, eff');print(np.round(R,2))
    print('truth inside 95%%: %d of %d; lower limit above 5.4 : %d; lower limit above 3 : %d'%(((R[:,0]>R[:,2])&(R[:,0]<R[:,4])).sum(),len(R),(R[:,2]>5.4).sum(),(R[:,2]>3).sum()));np.savetxt(f'planted_{kind}.csv',R,fmt='%.3f',delimiter=',',header='true_mass,period,lo,median,hi,share_below_3,eff',comments='')
