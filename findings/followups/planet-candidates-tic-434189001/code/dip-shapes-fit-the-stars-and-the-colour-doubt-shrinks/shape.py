"""Transit model fitted to the own TESS dip: does the length and roundness of the dip fit an orbit around THIS star? Free: size ratio k, impact b, a/R, middle. Quadratic edge darkening of the star in the TESS band is fixed (0.38, 0.22)."""
import numpy as np,pandas as pd
from multiprocessing import Pool
from tess import fold,S,mad
K=pd.read_csv('clock.csv'); K=K[K.circle==2.].set_index('star'); MR=dict(P1=(.84,.875,.10,.05),P2=(.91,.912,.10,.05),P3=(.70,.729,.08,.04)); u1,u2=.38,.22
rr=(np.arange(60)+.5)/60
def loss(z,k):
    # ring by ring: share of each ring of the star behind the disc
    z=np.atleast_1d(np.abs(z))[:,None]; r=rr[None]; mu=np.sqrt(1-rr**2); I=1-u1*(1-mu)-u2*(1-mu)**2; w=I*rr; w=w/w.sum()
    with np.errstate(all='ignore'): c=(z*z+r*r-k*k)/(2*z*r)
    c=np.where(z<1e-6,np.where(r<k,-1,1),c); return (np.arccos(np.clip(c,-1,1))/np.pi*w).sum(1)
def model(h,p,P):
    k,b,a,t=p; o=0
    for q in(-1/3,0,1/3): ph=2*np.pi*((h-t)/24+q*200/86400)/P; z=np.sqrt((a*np.sin(ph))**2+(b*np.cos(ph))**2); o=o+loss(z,k)
    return -o/3
def run(n):
    d=fold(n,2.); d=d[d.half==0]; k=K.loc[n]; P0,T0=S[n][6:8]; x=(d.x-(k['T']-T0)-(k.P-P0)*d.k)*24; b=(x*20).round()/20; g=pd.DataFrame(dict(b=b,r=d.r,w=1/d.e**2)); g['rw']=g.r*g.w; q=g.groupby('b').sum(); h,y,e=q.index.values,(q.rw/q.w).values,q.w.values**-.5; m=np.abs(h)<4; h,y,e=h[m],y[m],e[m]; e=e*1.15
    f=max(1.,1.); lp=lambda p: -np.inf if not(0<p[0]<.4 and 0<=p[1]<1+p[0] and 1.5<p[2]<60 and abs(p[3])<.3) else -.5*((((y-c0(p))/e)**2).sum())-np.log(p[2])
    def c0(p): z=model(h,p,k.P); return z+np.average((y-z)[np.abs(h)>1.3],weights=1/e[np.abs(h)>1.3]**2)
    M,R,eM,eR=MR[n]; aR=4.2083*M**(1/3)*k.P**(2/3)/R; best=None
    for s in range(4):
        rng=np.random.default_rng(s); p=np.array([.13,[.2,.5,.7,.85][s],[aR,aR*.8,aR,aR*1.2][s],0.]); L=lp(p); st=np.array([.004,.08,.5,.01]); C=[]; cov=None
        for i in range(9000):
            if i in(1500,3000,4500): cov=np.cov(np.array(C[-1200:]).T)*1.2+np.diag([1e-8]*4)
            q_=p+(rng.multivariate_normal(np.zeros(4),cov) if cov is not None else rng.normal(size=4)*st); l=lp(q_)
            if np.log(rng.random())<l-L: p,L=q_,l
            C.append(p.copy())
        C=np.array(C[4500:]); best=C if best is None else np.vstack([best,C]); 
    w=best; dens=lambda a:a**3*(2*np.pi/(k.P*86400))**2*3/(8*np.pi*0+4*np.pi)/6.674e-11/1410*1.0; rho=dens(w[:,2]); tic=M/R**3; pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]); mp=[np.median(w[i*4500:(i+1)*4500,2]) for i in range(4)]
    c=c0(np.median(w,0)); return n,len(d),pc(w[:,0]),pc(w[:,1]),pc(w[:,2]),aR,pc(rho),tic,tic*np.hypot(eM/M,3*eR/R),mp,((y-c)**2/e**2).sum(),len(h),list(zip(h,100*c))
if __name__=='__main__':
    with Pool(3) as p:
        for n,N,k,b,a,aR,rho,tic,et,mp,x2,m,c in p.map(run,S):
            f=lambda v:'%.3f (68%% %.3f to %.3f; 95%% %.3f to %.3f)'%(v[2],v[1],v[3],v[0],v[4]); print(n,'k',f(k),'| b',f(b)); print('   a/R',f(a),'expected for this star %.2f'%aR); print('   density of the star from the dip',f(rho),'Sun; from the catalogue %.2f+-%.2f'%(tic,et)); print('   four chains a/R',np.round(mp,2),'chi2 %.0f for %d'%(x2,m)); pd.DataFrame(c,columns=['h','v']).round(3).to_csv(f'model_{n}.csv',index=False)
