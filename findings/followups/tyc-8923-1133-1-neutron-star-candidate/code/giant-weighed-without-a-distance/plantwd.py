"""False alarms: a 1.38-sun white dwarf on the same orbit, added to the REAL Gaia passes of quiet neighbour stars. How often does it look as heavy as the real case?"""
import glob,sys
from jf import *
from orbit import base,lsq
def setup(k):
    d=load(k);M1=S[k][1];c,q=fit(d,M1,grid(k,np.random.default_rng(1)),nf=60);q=noise(d,q,M1);c,q=fit(d,M1,[q]);st=lambda q:[q,np.r_[q[0]+.2,q[1:]],np.r_[q[0]-.2,q[1:]]]
    cw,qw=fit(d,M1,st(q),M2=1.38);return d,M1,c,q,cw,qw,st
def one(a):
    k,f=a;d,M1,c,q,cw,qw,st=setup(k);r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return k,f,None
    B=base(r);W=1/r['s'];p,ch=lsq(B,r['y'],W);r['ja']=0.
    red=np.sqrt(ch/(len(W)-5));out=[]
    _,_,pt,g,K=solve(qw,d,M1);rng=np.random.default_rng(int(f[-9:-4]))
    for i in range(3):
        n=dict(r,tv=d['tv'],sv=d['sv'],jv=d['jv'],zp=d['zp']);o,rv,_=model(qw,n,M1);n['y']=r['y']-B@p+r['f']*pt[4]+o*(pt[4]+d['zp']);n['v']=rv+g+rng.normal(0,np.hypot(d['sv'],d['jv']))
        n['ja']=d['ja']
        # extra noise as in the real fit
        for j in np.r_[0,np.geomspace(.003,3,120)]:
            n['ja']=j
            if np.sum(solve(qw,n,M1)[0]**2)<=len(W)-9:break
        c1,q1=fit(n,M1,st(qw)+[q]);c0,_=fit(n,M1,st(qw),M2=1.38);out.append(((c0-c1)*np.sign(q1[6]-1.38),q1[6]))
    return k,red,out
if __name__=='__main__':
    from multiprocessing import Pool
    K=sys.argv[1:] or list(S);J=[(k,f) for k in K for f in sorted(glob.glob(f'nb/{k}_*.csv'))]
    with Pool(9) as p:R=p.map(one,J,chunksize=1)
    for k in K:
        d,M1,c,q,cw,qw,st=setup(k);x=[r for r in R if r[0]==k and r[2]];g=np.array([v for r in x for v in r[2]])
        if len(g)==0:continue
        print(f"{k} real: M2 {q[6]:.2f}, chi2 gain over 1.38 suns {cw-c:.1f} | planted white dwarfs in {len(x)} stars ({len(g)} runs; scatter/error {np.median([r[1] for r in x]):.2f}, max {max(r[1] for r in x):.2f}): gain median {np.median(g[:,0]):.1f}, 90% {np.percentile(g[:,0],90):.1f}, max {g[:,0].max():.1f}; mass 16-84% {np.percentile(g[:,1],16):.2f}-{np.percentile(g[:,1],84):.2f}, max {g[:,1].max():.2f}; as heavy as real {np.sum(g[:,1]>=q[6])}",flush=True)
