"""Known orbits planted in the real Gaia passes of quiet neighbour stars, with fake speeds and fake older motion of the same quality, and fitted like the real star"""
import glob
from prof import *
from orbit import base,lsq
def one(a):
    k,f,mt,rep=a;d,q,c=get(k);M1=S[k][1];r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return None
    rng=np.random.default_rng(int(f[-9:-4])+rep);qt=fitw(d,M1,[np.r_[q[:6],mt]],M2=mt,nf=100)[1];s=solvew(qt,d,M1);pt=s[2];n=dict(d,**r);B=base(r);W=1/r['s'];p,_=lsq(B,r['y'],W)
    o,rv,K=model(qt,n,M1);n['y']=r['y']-B@p+r['f']*pt[4]+o*(pt[4]+d['zp']);n['v']=rv+rng.normal(0,np.hypot(d['sv'],d['jv']))
    z=sky(qt,d['tn'],M1,1.)*(pt[4]+d['zp']);h,g=z[:,:25],z[:,25:];tw=d['tw'];n['obs']=[v+np.linalg.inv(L)@rng.normal(size=2) for v,L in zip([(g.mean(1)-h.mean(1))/d['dT'],(h@tw)/(tw@tw)],d['L'])]
    for j in np.r_[0,np.geomspace(.003,3,120)]:
        n['ja']=j
        if np.sum(solvew(qt,n,M1)[0]**2)<=len(r['y'])-6:break
    c1,q1=min((fitw(n,M1,[np.r_[qt[0]+u,qt[1:]]]) for u in(-.15,0,.2)),key=lambda x:x[0]);R=q[6];c2=min((fitw(n,M1,[np.r_[q1[0]+u,q1[1:6],R]],M2=R,nf=100)[0] for u in(0,.15)));return k,mt,q1[6],np.exp(q1[0]),(c2-c1)*np.sign(R-q1[6])
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(k,f,m,i) for k,ms in(('h29',(1.0,1.51)),('h18',(4.0,6.01))) for m in ms for f in sorted(glob.glob(f'nb/{k}_*.csv')) for i in range(6)]
    with Pool(8) as p:X=[x for x in p.map(one,J,chunksize=1) if x]
    for k,m in dict.fromkeys(x[:2] for x in X):
        v=np.array([x[2:] for x in X if x[:2]==(k,m)]);R=np.load(f'q_{k}_1.npy')[6];print('%s planted %.2f, %d tests: found median %.2f, 16-84%% %.2f-%.2f, min %.2f, max %.2f; period %.1f-%.1f; as heavy as the real %.2f: %d'%(k,m,len(v),np.median(v[:,0]),*np.percentile(v[:,0],[16,84]),v[:,0].min(),v[:,0].max(),*np.percentile(v[:,1],[16,84]),R,np.sum(v[:,0]>=R)))
