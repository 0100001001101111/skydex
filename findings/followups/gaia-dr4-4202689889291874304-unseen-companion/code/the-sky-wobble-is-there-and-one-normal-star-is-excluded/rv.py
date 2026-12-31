"""Own orbit from the speeds: all shapes and periods, how firm is the mass function? Emcee-like sampler (stretch moves), and leave-out tests."""
from common import *
def lp(p,m):
    P,K,g,h,k,ph,lj=p; e=np.hypot(h,k)
    if not(300<P<8000 and 0<K<200 and e<.95 and -3<lj<3.4 and -1.5<ph<1.5): return -np.inf
    s2=ev[m]**2+np.exp(2*lj); return -.5*((v[m]-rv(p[:6],tv[m]))**2/s2+np.log(s2)).sum()-np.log(P)-np.log(max(e,1e-3))
def sample(m,n=2500,W=40,seed=1):
    g=np.random.default_rng(seed); b=best(m); x=np.array([np.r_[b,1.]+g.normal(size=7)*[20,1,1,.05,.05,.02,.1] for _ in range(W)]); l=np.array([lp(q,m) for q in x]); out=[]
    for i in range(n):
        for h in (0,1):
            I=np.arange(h,W,2); J=np.arange(1-h,W,2)
            for j in I:
                z=(1+g.random())**2/2; o=x[g.choice(J)]; q=o+z*(x[j]-o); L=lp(q,m)
                if np.log(g.random())<6*np.log(z)+L-l[j]: x[j],l[j]=q,L
        if i>n//4 and i%5==0: out.append(x.copy())
    return np.vstack(out)
def best(m):
    B=None
    for P in (700,1100,1400,2000,3000):
        for h,k in ((.2,0),(-.2,0),(0,.3),(0,-.3)):
            for ph in (-.4,0,.4):
                try:o=least_squares(lambda p:(v[m]-rv(p,tv[m]))/np.hypot(ev[m],2),[P,25,50,h,k,ph],x_scale=[100,5,5,.1,.1,.1],max_nfev=60)
                except Exception: continue
                if np.hypot(*o.x[3:5])<.95 and o.x[1]>0 and (B is None or o.cost<B.cost): B=o
    return B.x
def job(a):
    n,m=a; b=best(m); s=sample(m); e=np.hypot(s[:,3],s[:,4]); f=fm(s[:,0],s[:,1],e); q=lambda x:'%.3g (%.3g-%.3g, 95%% %.3g-%.3g)'%tuple(np.percentile(x,[50,16,84,2.5,97.5])); np.save('s_%s.npy'%n.split()[0],s)
    return '%-22s N %d best P %.0f K %.1f e %.2f chi2 %.1f (constant %.0f)| P %s | K %s | e %s | mass function %s | extra noise %.1f'%(n,m.sum(),b[0],b[1],np.hypot(b[3],b[4]),(((v[m]-rv(b,tv[m]))/np.hypot(ev[m],2))**2).sum(),(((v[m]-np.average(v[m],weights=1/ev[m]**2))/np.hypot(ev[m],2))**2).sum(),q(s[:,0]),q(s[:,1]),q(e),q(f),np.median(np.exp(s[:,6])))
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as PE
    A=np.ones(len(v),bool); L=[('all',A),('no111',v<100),('no111_no14',(v<100)&(v>14))]
    print(len(v),len(ta),bl.sum(),'time span',np.ptp(tv)); 
    with PE(4) as ex:
        for x in ex.map(job,L): print(x)
