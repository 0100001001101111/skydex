"""Sky and speeds together for the 62.9-day orbit: the best compromise, limits on the speed of the star, and planted orbits"""
from hot import *;import hot
from multiprocessing import Pool
from scipy.optimize import minimize
def tot(q,scale,extra,dd=None,sign=1):
    if not(0<=q[1]<.93 and abs(q[0]*365.25-62.92)<.6):return 1e9,0
    c,p,_=lin(q);m,K,_,_=rvshape(q,p);return c+rvfit(sign*scale*m,extra),K
def opt(a):
    scale,extra,sg,e,f=a;P0=62.92/365.25;r=minimize(lambda q:tot(q,scale,extra,sign=sg)[0],[P0,e,f*P0],method='Nelder-Mead',options=dict(initial_simplex=[[P0,e,f*P0],[P0*1.001,e,f*P0],[P0,min(e+.15,.9),f*P0],[P0,e,(f+.08)*P0]],maxiter=250,xatol=1e-6,fatol=.02));c,p,_=lin(r.x);return a[:3]+(r.fun,c,r.x[1],rvshape(r.x,p)[1]*scale)
IX=[np.arange(10)!=k for k in range(10)]
def sim(seed):
    rng=np.random.default_rng(seed);q=Q[rng.integers(len(Q))];c,p,_=lin(q);m=rvshape(q,p)[0]*rng.choice([-1,1]);o=[]
    for mm in(m,0*m):
        v=mm+rng.normal(size=10)*np.hypot(d['sv'],X);w=1/d['sv']**2
        b=[min(np.sum(w[i]*(v[i]-np.sum(w[i]*v[i])/w[i].sum())**2) for i in IX)]   # calmest nine of ten
        o.append(b[0])
    return o
if __name__=='__main__':
    q0=np.load('q.npy');c0=lin(q0)[0]
    J=[(s,x,sg,e,f) for x in(0.,10.,20.) for s in(1.,0.) for sg in((1,-1) if s else (1,)) for e in(.05,.4,.7) for f in np.arange(0,1,.125)]
    with Pool(8) as pp:R=pp.map(opt,J,chunksize=2)
    for x in(0.,10.,20.):
        a=min((r for r in R if r[1]==x and r[0]==1),key=lambda r:r[3]);b=min((r for r in R if r[1]==x and r[0]==0),key=lambda r:r[3]);print('extra scatter %d km/s: speeds follow the orbit %.1f (sky %.1f, e %.2f, K %.0f) | speeds constant %.1f (sky %.1f) | difference %.1f'%(x,a[3],a[4],a[5],a[6],b[3],b[4],a[3]-b[3]))
    # orbits allowed by the sky alone
    rng=np.random.default_rng(1);cur=q0.copy();cc=c0;Q=[]
    for k in range(6000):
        n=cur+rng.normal(size=3)*[.0001,.05,.004]
        if 0<=n[1]<.93:
            cn=lin(n)[0]
            if rng.random()<np.exp((cc-cn)/2):cur,cc=n,cn
        if k>1000 and k%10==0:Q.append(cur)
    K=np.array([rvshape(q,lin(q)[1])[1] for q in Q]);print('speed of the star from the sky orbit: %.0f (%.0f to %.0f) km/s'%tuple(np.percentile(K,[50,2.5,97.5])))
    w=1/d['sv']**2;i=np.arange(10)!=8;g=np.sum((w*d['v'])[i])/w[i].sum();real=np.sum((w*(d['v']-g)**2)[i]);print('nine speeds, chi2 of a constant: real %.1f'%real)
    for X in(0.,10.,20.):
        S_=np.array([sim(s) for s in range(4000)]);print('extra scatter %d: planted 62.9-day orbit gives %.0f (5-95%%: %.0f-%.0f), as calm as real in %.1f%%; planted constant star %.0f, as calm in %.0f%%'%(X,np.median(S_[:,0]),*np.percentile(S_[:,0],[5,95]),100*np.mean(S_[:,0]<=real),np.median(S_[:,1]),100*np.mean(S_[:,1]<=real)))
