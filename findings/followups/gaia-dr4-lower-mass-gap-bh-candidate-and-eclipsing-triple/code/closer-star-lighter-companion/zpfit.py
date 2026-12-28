"""Zero point from orbits: in a binary with a dark companion, speeds and sky motion fix the distance. chi2 of six dark-companion binaries against the assumed zero point (no light, giant mass free by using only the mass function)."""
import csv,sys,numpy as np
import jf
from jf import *
jf.S={'bd48':('394291917765911552',1.42,.12,14.3),'t1068':('4317842949006530048',1.09,.11,6.9),'t1179':('2768541352135906688',1.12,.12,6.05),'t3236':('1921926469721826560',1.47,.11,13.5),'t8923':('5274668959928784256',1.24,.08,8.8),'t8694':('5887943560602692352',1.30,.26,17.6)}
jf.G4='g4all.csv'
def f(a):
    k,z=a;d=load(k);M=jf.S[k][1];c,q=fit(d,M,grid(k,np.random.default_rng(1)),nf=60);q=noise(d,q,M);d['zp']=z;return fit(d,M,[q,np.r_[q[0]+.15,q[1:]],np.r_[q[0]-.15,q[1:]]])[0]
if __name__=='__main__':
    from multiprocessing import Pool
    Z=np.arange(-.02,.161,.02);J=[(k,z) for k in jf.S for z in Z]
    with Pool(9) as p:C=np.array(p.map(f,J,chunksize=2)).reshape(6,-1)
    print('zero point ',' '.join('%6.2f'%z for z in Z))
    for k,c in zip(jf.S,C):print('%-6s     '%k,' '.join('%6.1f'%(x-c.min()) for x in c))
    c=C.sum(0);print('all         ',' '.join('%6.1f'%(x-c.min()) for x in c));p=np.polyfit(Z,c,2);z0=-p[1]/2/p[0];print('best %.3f +- %.3f'%(z0,p[0]**-.5))
