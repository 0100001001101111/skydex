"""Controls for the two companion masses: orbits with a known companion mass, added to the REAL Gaia passes of quiet neighbour stars, fitted exactly like the real star (positions plus speeds)."""
import glob,sys
from jf import *
from orbit import base,lsq
import orbit as Ob
from two import st
from scipy.optimize import brentq
def real(k):
    d=load(k);M1=S[k][1];P0=S[k][3];x=Ob.fit(d,starts=[(P0,e,P0*t) for e in(.03,.4) for t in np.arange(0,1,.2)]);B,Gg,A,F=x['lin'][5:9]
    s1,s2=np.arctan2(B-F,A+Gg),np.arctan2(-B-F,A-Gg);w0,O0=(s1+s2)/2,(s1-s2)/2;ci0=np.cos(np.radians(x['inc']));fm=(x['a0']/(x['plx']+d['zp']))**3/x['P']**2;m2=brentq(lambda m:m**3/(m+M1)**2-fm,.01,50)
    c,q=fit(d,M1,[[np.log(x['P']),x['e'],x['Tp'],w0+u,O0+v,c_,m2] for u,v in((0,0),(np.pi,np.pi),(np.pi,0),(0,np.pi)) for c_ in(ci0,-ci0)],nf=60);q=noise(d,q,M1);c,q=fit(d,M1,st(q));return d,M1,q
def one(a):
    f,k,d,M1,q=a;r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return None
    B=base(r);W=1/r['s'];p,ch=lsq(B,r['y'],W);red=np.sqrt(ch/(len(W)-5));_,_,pt,g,K=solve(q,d,M1);rng=np.random.default_rng(int(f[-9:-4]));out=[]
    for mt in(q[6],1.38):
        qt=np.array(q,float);qt[6]=mt;n=dict(r,tv=d['tv'],sv=d['sv'],jv=d['jv'],zp=d['zp'],ja=0.);o,rv,_=model(qt,n,M1);n['y']=r['y']-B@p+r['f']*pt[4]+o*(pt[4]+d['zp']);n['v']=rv+g+rng.normal(0,np.hypot(d['sv'],d['jv']))
        for j in np.r_[0,np.geomspace(.003,3,120)]:
            n['ja']=j
            if np.sum(solve(qt,n,M1)[0]**2)<=len(W)+len(n['v'])-13:break
        out.append(fit(n,M1,st(qt))[1][6])
    return k,red,out
if __name__=='__main__':
    from multiprocessing import Pool
    R={k:real(k) for k in('kd','k2')};J=[(f,k)+R[k] for k in R for f in sorted(glob.glob(f'nb/{k}_*.csv'))[:27]]
    with Pool(8) as p:X=[x for x in p.map(one,J,chunksize=1) if x]
    for k in R:
        x=[r for r in X if r[0]==k];q=R[k][2]
        if not x:continue
        for j,mt in enumerate((q[6],1.38)):
            v=np.array([r[2][j] for r in x]);print(f"{k} real {q[6]:.3f} | planted {mt:.3f} in {len(x)} stars: found median {np.median(v):.3f}, 16-84% {np.percentile(v,16):.3f}-{np.percentile(v,84):.3f}, min {v.min():.3f}, max {v.max():.3f}; at or below the real value: {np.sum(v<=q[6]+1e-9)}")
