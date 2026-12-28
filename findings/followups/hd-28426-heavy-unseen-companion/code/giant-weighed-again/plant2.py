"""Known companions planted in the real Gaia passes of quiet neighbour stars, fitted like the real stars"""
import glob
import grif as G
from grif import *
from orbit import base,lsq
def one(a):
    k,f,d,M1,q,ms=a;r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return None
    B=base(r);W=1/r['s'];p,_=lsq(B,r['y'],W);_,_,pt,g,_=solve(q,d,M1);rng=np.random.default_rng(int(f[-9:-4]));o_=[]
    for mt in ms:
        qt=np.array(q,float);qt[6]=mt;n=dict(r,tv=d['tv'],sv=d['sv'],jv=d['jv'],zp=d['zp'],ja=0.);o,rv,K=model(qt,n,M1);n['y']=r['y']-B@p+r['f']*pt[4]+o*(pt[4]+d['zp']);n['v']=rv+g+rng.normal(0,np.hypot(d['sv'],d['jv']))
        for j in np.r_[0,np.geomspace(.003,3,120)]:
            n['ja']=j
            if np.sum(solve(qt,n,M1)[0]**2)<=len(r['y'])-9:break
        if k=='h28':   # early speeds: same kind of constraint, around the planted orbit
            off=rng.normal(size=5);p0=pen(qt,K);G.pen=lambda Q,k_,p0=p0,off=off:(lambda v:np.where(np.arange(5)==3,(v-p0+180/8.)%(360/8.)-180/8.,v-p0)+off)(pen(Q,k_))
        o_.append(gfit(n,M1,[qt],use=k=='h28')[1][6]);G.pen=pen
    return k,o_
if __name__=='__main__':
    from multiprocessing import Pool
    J=[]
    for k,ms in(('h28',(1.38,None)),('h17',(2.35,None))):
        d,q=prep(k);q=gfit(d,S[k][1],[q],use=k=='h28')[1];ms=(ms[0],q[6]);J+=[(k,f,d,S[k][1],q,ms) for f in sorted(glob.glob(f'nb/{k}_*.csv'))]
    with Pool(6) as p:X=[x for x in p.map(one,J,chunksize=1) if x]
    for k in('h28','h17'):
        a=next(j for j in J if j[0]==k)
        for i,m in enumerate(a[5]):v=np.array([x[1][i] for x in X if x[0]==k]);print(f'{k} real {a[4][6]:.2f} | planted {m:.2f} in {len(v)} stars: median {np.median(v):.3f}, 16-84% {np.percentile(v,16):.3f}-{np.percentile(v,84):.3f}, min {v.min():.3f}, max {v.max():.3f}, as heavy as the real one {np.sum(v>=a[4][6])}')
