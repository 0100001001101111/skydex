"""Speeds and positions together. Free: orbit, tilt, direction, parallax, the neighbour's pull (free curve), and F = seen wobble / wobble if all light comes from the moving star.
F = 1: companion dark. F < 1: companion shines."""
import sys
from common import *
NODE=np.array([0,30,60,90,120,160,220,320,480,720.])
def hat(e): 
    a=np.abs(e); H=np.zeros((len(e),len(NODE)-2))
    for j in range(1,len(NODE)-1): H[:,j-1]=np.interp(a,NODE[j-1:j+2],[0,1,0],left=0,right=0)
    return H*np.sign(e)[:,None]
H0=hat(eta)*1.; XL=np.c_[S,C,S*tr,C*tr]
class D: pass
def setup(mode='all',drop=None,y=None,vv=None):
    d=D(); m=np.ones(len(ta),bool); 
    if mode=='clean': m=~bl
    if mode=='first': m=ta<np.median(ta)
    d.m=m; d.X=np.c_[XL,H0][m]; d.X=d.X[:,np.abs(d.X).sum(0)>1e-9]; d.y=(ya if y is None else y)[m]; d.pr=np.where(np.arange(d.X.shape[1])<4,1/100.,1/3.); k=np.ones(len(tv),bool)
    if drop is not None: k=v<drop
    d.k=k; d.v=(v if vv is None else vv)[k]; return d
def model(p):  # sky path of the photocentre along the scan, without parallax
    P,K,g,h,k,ph,lj,ci,Om,F,plx,ln=p; e=np.hypot(h,k); w=np.arctan2(k,h); E=kep(ta,P,e,ph*P); X=np.cos(E)-e; Y=np.sqrt(1-e*e)*np.sin(E); si=np.sqrt(1-ci*ci)
    a=K*P*86400*np.sqrt(1-e*e)/2/np.pi/1.495979e8/si*plx*F; cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(Om),np.sin(Om)
    A,B,Fq,G=cw*cO-sw*sO*ci,cw*sO+sw*cO*ci,-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci; return a*((A*X+Fq*Y)*C+(B*X+G*Y)*S)
def lp(p,d):
    P,K,g,h,k,ph,lj,ci,Om,F,plx,ln=p; e=np.hypot(h,k)
    if not(700<P<4000 and 0<K<100 and e<.9 and -3<lj<3 and abs(ph)<1.5 and abs(ci)<.999 and -.5<F<2 and 0<plx<1.5 and -5<ln<1): return -np.inf
    s2=ev[d.k]**2+np.exp(2*lj); L=-.5*((d.v-rv(p[:6],tv[d.k]))**2/s2+np.log(s2)).sum()-np.log(max(e,1e-3))
    r=d.y-plx*pf[d.m]-model(p)[d.m]; s=ea[d.m]**2+np.exp(2*ln); W=d.X/s[:,None]; I=W.T@d.X+np.diag(d.pr**2); b=W.T@r; return L-.5*((r*r/s).sum()-b@np.linalg.solve(I,b)+np.log(s).sum()+np.linalg.slogdet(I)[1])
def sample(d,n=2600,W=48,seed=1,F0=None):
    from rv import best
    g=np.random.default_rng(seed); b=best(np.ones(len(v),bool)); 
    # start: many random tilts, keep the best
    c=[np.r_[b+g.normal(size=6)*[15,1,1,.04,.04,.01],1,g.uniform(-.95,.95),g.uniform(0,2*np.pi),g.uniform(.1,1.3),g.uniform(.25,.45),-1.5] for _ in range(1500)]; l=np.array([lp(q,d) for q in c]); o=np.argsort(-l)[:W]; x=np.array(c)[o]; l=l[o]; out=[]; LL=[]
    for i in range(n):
        for h in (0,1):
            I=np.arange(h,W,2); J=np.arange(1-h,W,2)
            for j in I:
                if g.random()<.7: z=(1+g.random())**2/2; u=x[g.choice(J)]; q=u+z*(x[j]-u); e=11*np.log(z)
                else: a_,b_=x[g.choice(J,2,replace=False)]; q=x[j]+(a_-b_)*.55*g.choice([1,1.8])+g.normal(size=12)*1e-4; e=0
                L=lp(q,d)
                if np.log(g.random())<e+L-l[j]: x[j],l[j]=q,L
        if i>n//2 and i%5==0: out.append(x.copy()); LL.append(l.copy())
    return np.vstack(out),np.hstack(LL)
def job(a):
    nm,mode,drop=a; d=setup(mode,drop); s,l=sample(d); np.save('j_%s.npy'%nm,s); inc=np.degrees(np.arccos(abs(s[:,7]))); e=np.hypot(s[:,3],s[:,4]); f=fm(s[:,0],s[:,1],e); q=lambda x:'%.3g (%.3g-%.3g; 95%% %.3g-%.3g)'%tuple(np.percentile(x,[50,16,84,2.5,97.5]))
    return '%-14s F %s | tilt %s | parallax %s | P %s | K %s | e %s | mass function/sin3i %s | scatter %.3f mas | best lp %.1f'%(nm,q(s[:,9]),q(inc),q(s[:,10]),q(s[:,0]),q(s[:,1]),q(e),q(f/(1-s[:,7]**2)**1.5),np.exp(np.median(s[:,11])),l.max())
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as PE
    with PE(4) as ex:
        for x in ex.map(job,[('all','all',None),('no111','all',100.),('clean','clean',None),('clean_no111','clean',100.)]): print(x,flush=True)
