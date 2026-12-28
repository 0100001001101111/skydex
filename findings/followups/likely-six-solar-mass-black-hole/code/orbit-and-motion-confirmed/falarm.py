"""False-alarm rate of the speed signal for the four best templates: visits shuffled 1,000 times each; and without the two strongest visits."""
from spd import *
from multiprocessing import Pool
O=np.load('orb.npy');S=load();t=np.array([s[0] for s in S]);Q=O[np.random.default_rng(4).integers(0,len(O),30)];z0=np.argmin(abs(KG))
def st(L,tt):
    M=np.array([grid(L/2.03,tt,q) for q in Q]);pr=[np.logaddexp(np.interp(q[4],KG,m),np.interp(-q[4],KG,m))-np.log(2) for m,q in zip(M,Q)];return np.logaddexp.reduce(pr)-np.log(len(Q))-M[:,z0].mean()
def go(a):
    L,s=a;return st(L[np.random.default_rng(s).permutation(len(t))],t)
def drop(a):
    L,i=a;m=np.arange(len(t))!=i;return st(L[m],t[m])
if __name__=='__main__':
    LL=[]
    with Pool(9) as p:
        for f,n in(('3372625581744881536','8661 K, 22 km/s'),('893856194074762496','8446 K, 79 km/s'),('6103106166359323136','9359 K, 93 km/s'),('4125160094597287936','7486 K, 17 km/s')):
            L,_=like(S,tmpl(f'tp/{f}.csv'));a=st(L,t);z=np.array(p.map(go,[(L,s) for s in range(1000)],chunksize=25));dr=np.array(p.map(drop,[(L,i) for i in range(len(t))]));w=np.argsort(dr)[:2];m=np.ones(len(t),bool);m[w]=0
            print(f"{n}: ln odds {a:+.1f}; shuffled 50/95/99.9% {np.percentile(z,[50,95,99.9]).round(1)}; as good {np.sum(z>=a)}/1000; without the strongest visit {dr.min():+.1f}, without two {st(L[m],t[m]):+.1f}",flush=True)
