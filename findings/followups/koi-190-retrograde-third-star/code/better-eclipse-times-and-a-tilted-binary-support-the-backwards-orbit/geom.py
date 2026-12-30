"""Real eclipse shape from the 1-minute raw light: star radius and tilt. Dark disc in front of a limb-darkened star, plus light of other stars."""
from kt import *
MS,G=1.0,0.000295912208; RS=.00465047
s_,w_=np.polynomial.legendre.leggauss(40); s_=(s_+1)/2; w_=w_/2; cm=(1-np.cos(np.pi*s_))/2; dm=np.pi*np.sin(np.pi*s_)/2*w_
def loss(z,k,u1,u2):   # share of star light hidden, centres z star radii apart: rings of the star, exact covered angle
    z=np.maximum(np.abs(z),1e-6)[:,None]; lo=np.maximum(0,z-k); hi=np.minimum(1,z+k); d=np.clip(hi-lo,0,None); r=lo+d*cm; mu=np.sqrt(np.clip(1-r*r,0,None))
    ang=np.arccos(np.clip((r*r+z*z-k*k)/np.maximum(2*r*z,1e-12),-1,1)); return (2*r*ang*(1-u1*(1-mu)-u2*(1-mu)**2)*d*dm).sum(1)/(np.pi*(1-u1/3-u2/6))
B=pd.read_csv('best.csv'); B=B[B.src=='s']; T,F,E=load('slc','SAP_FLUX'); rng=np.random.default_rng(1); X=[];Y=[];Q=[]
for n,tc in zip(B.epoch,B.tc):
    m=abs(T-tc)<.35; x=T[m]-tc; f=F[m]; o=abs(x)>.115; p=np.polyfit(x[o],f[o],2); X.append(x);Y.append(f/np.polyval(p,x));Q.append(np.full(len(x),n))
X,Y,Q=map(np.concatenate,(X,Y,Q)); b=np.linspace(-.13,.13,88); xc=(b[1:]+b[:-1])/2; ids=np.unique(Q)
M=np.array([[np.median(Y[(Q==n)&(X>=l)&(X<h)]) if ((Q==n)&(X>=l)&(X<h)).sum()>2 else np.nan for l,h in zip(b[:-1],b[1:])] for n in ids])
y=np.nanmean(M,0); e=np.nanstd(M,0)/np.sqrt(np.isfinite(M).sum(0)); e=np.sqrt(e**2+(1e-5)**2); print('eclipses',len(ids),'error per 4.3-min bin %.0f ppm'%(1e6*np.median(e)))
def fit(yy,mA=1.24,RB=None,sB=.02,bfix=None,start=(1.3,.6),ld=(.35,.28)):
    mB=.196*(mA/1.24)**(2/3); a=(G*(mA+mB)*(P/2/np.pi)**2)**(1/3)/RS; v=2*np.pi*a/P
    if RB is None: RB=.22
    def mod(q):
        R,be,rb,D,u1,u2,c,off=q; z=np.sqrt((v*(xc-off)/R)**2+be**2); return 1+c-D*loss(z,rb/R,u1,u2)
    def res(q):
        q=np.array(q); 
        if bfix is not None: q[1]=bfix
        return np.r_[(yy-mod(q))/e,(q[2]-RB)/sB,(q[4]-ld[0])/.1,(q[5]-ld[1])/.1]
    r=min((least_squares(res,[R0,b0,RB,.4,*ld,0,0],bounds=([.6,0,.1,.02,0,-.2,-1e-3,-.01],[3,.95,.4,1.2,1,1,1e-3,.01]),x_scale=[.1,.1,.02,.1,.1,.1,1e-4,1e-3]) for R0,b0 in((1.4,.7),(1.05,.3),(1.2,.55))),key=lambda r:r.cost); return r,mod
def boot(s):
    g=np.random.default_rng(s); w=g.integers(0,len(ids),len(ids)); return fit(np.nanmean(M[w],0),RB=g.normal(.22,.02))[0].x[:2]
def bf(a): q=fit(y,bfix=a[0],sB=a[1])[0]; return a,2*q.cost,q.x
if __name__=='__main__':
    from multiprocessing import Pool
    for sB in(.02,.05):
        r,mod=fit(y,sB=sB); print('radius of small star 0.22 ± %.2f: R %.3f, b/R %.3f, R_B %.3f, star light share %.2f, u %.2f %.2f; chi2 %.0f for %d bins'%(sB,*r.x[:6],2*r.cost,len(y)))
    r,mod=fit(y); print('tilt from edge-on %.2f deg'%np.degrees(np.arcsin(r.x[1]*r.x[0]/((G*(1.24+.196)*(P/2/np.pi)**2)**(1/3)/RS))),'residual rms ppm',round(1e6*np.std(y-mod(r.x))))
    with Pool(9) as p: bt=np.array(p.map(boot,range(200))); BF=p.map(bf,[(b,s) for s in(.02,.05) for b in(0,.2,.3,.4,.5,.55,.6,.65,.7,.75,.8)])
    print('bootstrap over eclipses: R',np.percentile(bt[:,0],[2.5,16,50,84,97.5]).round(3),'b/R',np.percentile(bt[:,1],[2.5,16,50,84,97.5]).round(3)); np.save('boot.npy',bt)
    for a,c,x in BF: print('small star ±%.2f, b/R fixed %.2f: chi2 %.0f R %.2f R_B %.3f share %.2f u %.2f %.2f'%(a[1],a[0],c,x[0],x[2],x[3],x[4],x[5]))
    for mA in(.9,1.0,1.1,1.4,1.6): q=fit(y,mA=mA,RB=.22*(mA/1.24)**.6)[0]; print('mass %.1f: R %.2f b/R %.2f chi2 %.0f'%(mA,*q.x[:2],2*q.cost))
