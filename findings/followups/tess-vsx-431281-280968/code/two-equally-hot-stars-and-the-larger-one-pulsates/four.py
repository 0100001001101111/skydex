"""Eclipses, the 0.13228 d wave and the Gaia depth fitted together, for four cases: which star is hidden in the deeper eclipse, and which star pulsates.
Star 1 is the one behind at the deeper eclipse. The wave is dimmed with the covered share of its star."""
from ecl import *
from multiprocessing import Pool
TG=np.array([2524.65411693-1802.5]); FW=1/.13228
def parts(t,p,U1,U2,ex):
    T,P,h,k,s,q,ci,L2=p; R1=s/(1+q); R2=q*R1; b1=np.zeros(len(t)); b2=np.zeros(len(t))
    for o in(-.33,0,.33):
        d,a=geom(t+o*ex,T,P,h,k,ci); g=a&(d<s); b1[g]+=blocked(d[g],R1,R2,*U1)/3; g=~a&(d<s); b2[g]+=blocked(d[g],R2,R1,*U2)/3
    return b1,b2
C_,S_=np.cos(2*np.pi*t*FW),np.sin(2*np.pi*t*FW)
MS={s:se==s for s in SE}; ME={q:ev==q for q in EV}
def res4(v,U1,U2,pul,gaia=True,full=False,w0=None):
    p=v*X; b1,b2=parts(t,p,U1,U2,ex); m=-(1-p[7])*b1-p[7]*b2; vis=1-(0 if pul==0 else b1 if pul==1 else b2); r=np.zeros(len(t)); keep={}
    for s,g in MS.items():
        cols=[m[g]]+([] if pul==0 else [C_[g]*(vis if np.isscalar(vis) else vis[g]),S_[g]*(vis if np.isscalar(vis) else vis[g])])
        for q in np.unique(ev[g]): z_=(ev[g]==q)*1.; cols+=[z_,z_*(t[g]-t[g][ev[g]==q].mean())]
        A=np.array(cols).T/e[g][:,None]; b=np.linalg.lstsq(A,y[g]/e[g],rcond=None)[0]; r[g]=y[g]/e[g]-A@b; keep[s]=b[:3]
    if full: return r,keep,m
    if gaia: x1,x2=parts(TG,p,U1,U2,np.array([.0005])); dm=-2.5*np.log10(1-(1-p[7])*x1[0]-p[7]*x2[0]); r=np.r_[r,(dm-.1933)/.008]
    return r
def fit4(U1,U2,pul,x0,gaia=True):
    a=(U1,U2,pul,gaia); J=lambda v,*b:np.array([(res4(v+h,*b)-res4(v-h,*b))/.1 for h in np.eye(8)*.05]).T
    r=least_squares(res4,x0/X,jac=J,args=a,loss='soft_l1',x_scale=1.,max_nfev=25); return 2*r.cost,r.x*X
def job(a):
    q0,c0,U1,U2,pul,ga=a; return a,*fit4(U1,U2,pul,np.array([3053.9433,21.19954,-.377,-.12 if q0<1 else -.08,.0995,q0,c0,.18 if q0<1 else .81]),ga)
if __name__=='__main__':
    UL=((.2,.3),(.4,.25)); L=[(q,c,u,w,k,g) for q in(.48,2.15) for c in(.015,) for u in UL for w in UL for k in(0,1,2) for g in(True,False)]
    with Pool(9) as pl: R=pl.map(job,L,chunksize=1)
    for g in(True,False):
        print('with the Gaia depth' if g else 'without the Gaia depth')
        for side in(0,1):
            for k in(0,1,2):
                c,a,x=min(((c,a,x) for a,c,x in R if a[5]==g and a[4]==k and (a[0]>1)==side),key=lambda z_:z_[0]); print('  hidden first: %s, wave from %s: chi2 %.1f'%('smaller' if x[5]>1 else 'larger ','none   ' if k==0 else 'smaller' if (k==1)==(x[5]>1) else 'larger ',c),'e %.3f w %.0f sum %.4f ratio(2/1) %.3f cosi %.4f L2 %.3f limb %s %s'%(np.hypot(*x[2:4]),np.degrees(np.arctan2(x[3],x[2]))%360,x[4],x[5],x[6],x[7],a[2],a[3]))
