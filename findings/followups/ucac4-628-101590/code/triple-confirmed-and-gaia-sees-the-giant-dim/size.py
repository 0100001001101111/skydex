"""UCAC4 628-101590: size of the delay (pair motion / giant motion), fitted straight to the light curves with a plain dip shape, the delay pattern coming from Gaia alone.
Planted delays of known size go through the same steps, and through the learned-shape method of gt.py."""
import sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from gt import C,cov,bin30,tmpl,shift
from scipy.linalg import cho_factor
import cut,ecl
from triple import ltt,get,solve,kepler
from bend import tr,white as dense
import scipy.sparse as sp
def white(O,mod=None,band=160):   # whitening matrices are nearly empty far from the diagonal
    return dense(O,mod)
P0=.9828905;x=np.load('x.npy')
def sun(t):return ltt(x[:7],2000+(t+2457000-2451545)/365.25-2017.5,x[7])[1]/86400    # giant's light delay, days
def data(src,rad,skip=()):
    O=cut.lcs('a',C['a']['S'],rad) if src=='cut' else ecl.lc(C['a']['tic']);return [(s,*bin30(t,y)) for s,t,y in O if s not in skip]
def cols(t,T0,P,w,g,h,q):
    u=t+q*sun(t);a=((u-T0)/P+.5)%1-.5;b=((u-T0)/P-h+.5)%1-.5;return tr(a*P,w,g),tr(b*P,w,g)
def full(p):return 2433.42+p[0],P0+p[1]/700,p[2],p[3],p[4],p[5]
def res(p,O,W,out=False):
    T0,P,w,g,h,q=full(p);n=len(O);A=[];Y=[]
    for i,(s,t,y) in enumerate(O):
        a,b=cols(t,T0,P,w,np.clip(g,.05,1),h,q);Z=np.zeros((len(t),n+2));Z[:,0]=-a;Z[:,1]=-b;Z[:,2+i]=1;A.append(W[i]@Z);Y.append(W[i]@y)
    A,Y=np.concatenate(A),np.concatenate(Y);c=np.linalg.lstsq(A,Y,rcond=None)[0];return (Y-A@c,c) if out else Y-A@c
def go(O,W,q0=.8,fixh=False):
    s=min(np.arange(-.5,.5,.02),key=lambda s:np.sum(res([s,0,.14,.5,.5,q0],O,W)**2)) if q0==.8 else 0
    r=least_squares(res,[s,0,.14,.5,.497,q0],args=(O,W),x_scale=[.002,.003,.02,.1,.003,.1],diff_step=[1e-3]*6,max_nfev=25);C_=np.linalg.inv(r.jac.T@r.jac);return r.x,np.sqrt(np.diag(C_)),2*r.cost
def mods(O,p,c):
    o=[]
    for s,t,y in O:a,b=cols(t,*full(p)[:3],np.clip(p[3],.05,1),p[4],p[5]);o.append(-c[0]*a-c[1]*b)
    return o
def learned(O):         # the method of gt.py: shape from the data, one time per sector
    P=.982891;T0=2433.44;sh=np.array([-.8*np.mean(sun(t)) for s,t,y in O])*0;j=2
    v,ph=ecl.bls(O[j][1],O[j][2],P,.1);m=O[j][1].mean();T0=m+((ph-(m/P)%1)%1)*P
    for it in range(4):
        X,M=tmpl(O,P,T0,sh) if it else tmpl([O[j]],P,T0,[0]);R=[]
        for i,(s,t,y) in enumerate(O):
            r=y-np.interp(((t-T0-sh[i])/P)%1,X,M) if it else y;L=cho_factor(cov(t,r-r.mean()));R.append(shift(t,y,L,X,M,P,T0,sh[i],.045 if it<2 else .012)[:2])
        sh=np.array([a[0] for a in R])
    e=np.array([a[1] for a in R]);tm=np.array([a[1].mean() for a in O]);A=np.array([np.ones(len(O)),tm-2700,-sun(tm)]).T/e[:,None];return np.linalg.lstsq(A,sh/e,rcond=None)[0][2]
def job(a):
    kind,src,rad,skip,seed,q=a;O=data(src,rad,skip);W=white(O);p,e,c=go(O,W);_,cc=res(p,O,W,True);W=white(O,mods(O,p,cc));p,e,c=go(O,W);_,cc=res(p,O,W,True)
    if kind=='real':return a,p,e,c,cc[:2],sum(len(o[1]) for o in O)
    m=mods(O,p,cc);p2=p.copy();p2[5]=q;m2=mods(O,p2,cc);rng=np.random.default_rng(seed);O2=[(s,t,b+np.roll((y-a_)[::-1],rng.integers(len(t)))) for (s,t,y),a_,b in zip(O,m,m2)];r=go(O2,W);return a,r[0][5],r[1][5],learned(O2)
if __name__=='__main__':
    J=[('real','cut',2.3,(),0,0),('real','cut',1.6,(),0,0),('real','qlp',0,(14,15),0,0)]+[('real','cut',2.3,(s,),0,0) for s in(14,15,41,55,75,82)]+[('pl','cut',2.3,(),s,q) for q in(.73,.81) for s in range(12)]
    with Pool(8) as p:Z=p.map(job,J,chunksize=1)
    for a,p,e,c,cc,n in Z[:9]:print(a[1:4],'size %.3f +- %.3f | second dip at %.4f+-%.4f width %.3f d depths %.0f/%.0f period %.7f chi2 %.0f/%d'%(p[5],e[5],p[4],e[4],p[2],*cc,P0+p[1]/700,c,n))
    for q in(.73,.81):
        g=np.array([z[1:] for z in Z[9:] if z[0][5]==q]);print('planted %.2f: plain shape mean %.3f scatter %.3f (stated %.3f); learned shape mean %.3f scatter %.3f'%(q,g[:,0].mean(),g[:,0].std(ddof=1),np.median(g[:,1]),g[:,2].mean(),g[:,2].std(ddof=1)))
