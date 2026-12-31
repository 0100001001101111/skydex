from spec import *
from multiprocessing import Pool
z=0*t; rng=np.random.default_rng(1)
_,T0=fit([z],[1.],full=True)
# residuals of each real spectrum round its own best static fit: kept as real noise, moved between spectra
RES=[d[2]-1-interp(d[1])@T0 for d in D]; night=np.round(t*2).astype(int); un=np.unique(night)
def g(S,Y=None):
    c0=fit([z],[1.],Y=Y); return [c0-fit([K*S],[1.],Y=Y) for K in (-2.5,-.74,.74,2.5)]+[c0-fit([k*S,-k*S],[.5,.5],Y=Y) for k in (6,7,8,8.6,10,12)]
def perm(s):
    r=np.random.default_rng(s); q=r.permutation(len(un)); S=np.array([S0[night==un[q[i]]][0] for i in range(len(un))])[np.searchsorted(un,night)]; return g(S)
def sharp():
    # single-star template sharpened so that twins blended look like the observed mean
    return T0
def plant(a):
    kind,s=a; r=np.random.default_rng(1000+s); Y=[]
    q=r.permutation(len(D))
    for j,d in enumerate(D):
        n=np.interp(d[1],D[q[j]][1],RES[q[j]])*SG[j]/SG[q[j]]
        if kind=='twin': m=.5*(interp(d[1]-8.6*S0[j])+interp(d[1]+8.6*S0[j]))@T0
        elif kind=='bd': m=interp(d[1]-.74*S0[j])@T0
        else: m=interp(d[1])@T0
        Y.append(1+m+n)
    return g(S0,Y)
if __name__=='__main__':
    np.set_printoptions(linewidth=200,precision=1,suppress=True)
    print('columns: one star -2.5 -0.74 +0.74 +2.5 | twins 6 7 8 8.6 10 12'); real=np.array(g(S0)); print('real   ',real)
    with Pool(9) as p:
        X=np.array(p.map(perm,range(300))); print('orbit phases shuffled between nights: mean',X.mean(0)); print(' std ',X.std(0)); print(' share at or above real',(X>=real).mean(0).round(3))
        for k in ('none','bd','twin'):
            Z=np.array(p.map(plant,[(k,s) for s in range(60)])); print('planted',k,'mean',Z.mean(0)); print('    std',Z.std(0))
