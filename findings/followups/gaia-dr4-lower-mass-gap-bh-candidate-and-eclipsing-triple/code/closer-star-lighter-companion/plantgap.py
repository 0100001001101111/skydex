"""Known companions planted in the REAL Gaia passes of 16 quiet neighbours of 5388401961667825408, then weighed like the real one (giant 1.444 suns)."""
import glob
from gap import *
from orbit import base,lsq
def one(a):
    f,truth=a;d=load('gap');M1=1.444;c,q=fit(d,M1,grid('gap',np.random.default_rng(1)),nf=60);q=noise(d,q,M1);c,q=fit(d,M1,st(q));qt=fit(d,M1,st(q),M2=truth)[1]
    r=reduce_epochs(list(csv.DictReader(open(f))));B=base(r);W=1/r['s'];p,ch=lsq(B,r['y'],W);_,_,pt,g,K=solve(qt,d,M1);rng=np.random.default_rng(int(f[-9:-4]));o=[]
    for i in range(3):
        n=dict(r,tv=d['tv'],sv=d['sv'],jv=d['jv'],zp=d['zp'],ja=0.);oo,rv,_=model(qt,n,M1);n['y']=r['y']-B@p+r['f']*pt[4]+oo*(pt[4]+d['zp']);n['v']=rv+g+rng.normal(0,np.hypot(d['sv'],d['jv']))
        for j in np.r_[0,np.geomspace(.003,3,120)]:
            n['ja']=j
            if np.sum(solve(qt,n,M1)[0]**2)<=len(W)-9:break
        c,qq=fit(n,M1,st(qt)+[q]);c9=fit(n,M1,st(qt)+[qq],M2=2.9)[0]-c;n['zp']=0.;o.append((qq[6],c9,fit(n,M1,st(qq)+[qt])[1][6]))
    return truth,o
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(f,t) for t in(2.02,2.9) for f in sorted(glob.glob('nb/gap_*.csv'))]
    with Pool(9) as p:R=p.map(one,J,chunksize=1)
    for t in(2.02,2.9):
        x=np.array([v for r in R if r[0]==t for v in r[1]]);print(f"planted {t}: {len(x)} runs, weighed median {np.median(x[:,0]):.2f} (16-84% {np.percentile(x[:,0],16):.2f}-{np.percentile(x[:,0],84):.2f}); at 2.05 or lighter {np.sum(x[:,0]<=2.05)}, at 2.9 or heavier {np.sum(x[:,0]>=2.9)}; chi2 cost of 2.9 as large as real (13.7): {np.sum(x[:,1]>=13.7)}; weighed without the correction: median {np.median(x[:,2]):.2f} (16-84% {np.percentile(x[:,2],16):.2f}-{np.percentile(x[:,2],84):.2f})",flush=True)
