"""Eclipse model: two limb-darkened round stars, circular orbit. Fits the TESS light, then sizes and weights with the Gaia speeds."""
import numpy as np,sys
from scipy.optimize import least_squares
from multiprocessing import Pool
x,wg=np.polynomial.legendre.leggauss(40)
def blocked(d,R,r,u1,u2):
    """light lost (fraction) of a disc of radius R behind a disc of radius r at distance d"""
    q=(x+1)/2; rr=R*np.sin(q*np.pi/2); w=wg/2*np.pi/2*R*np.cos(q*np.pi/2); mu=np.sqrt(np.clip(1-(rr/R)**2,0,1)); I=1-u1*(1-mu)-u2*(1-mu)**2; d=np.maximum(np.asarray(d)[:,None],1e-9)
    c=(rr**2+d**2-r*r)/(2*rr*d+1e-15); a=np.arccos(np.clip(c,-1,1)); return (a*(2*rr*I*w)).sum(1)/(np.pi*R*R*(1-u1/3-u2/6))
def model(p,t,U=(.25,.3),n=3,ex=120/86400):
    T,P,s,k,ci,J=p[:6]; l3=p[6] if len(p)>6 else 0.; R1=s/(1+k); R2=k*R1; L2=J*k*k; f=0
    for o in (np.arange(n)-(n-1)/2)/n*ex:
        ph=2*np.pi*(t+o-T)/P; d=np.sqrt(np.sin(ph)**2+(ci*np.cos(ph))**2); a=np.cos(ph)>0; m=np.ones(len(t)); g=d<s
        z=a&g; m[z]-=blocked(d[z],R1,R2,*U)/(1+L2); z=~a&g; m[z]-=L2*blocked(d[z],R2,R1,*U)/(1+L2); f=f+m/n
    return f*(1-l3)+l3
def load(s): t,f=np.loadtxt('lc%s.csv'%s,delimiter=',',skiprows=1).T; ph=((t-.9519)/.983124+.25)%.5-.25; g=abs(ph)<.045; return t[g],f[g]
P0=.983124; T42=.9519+P0*np.round((2460.)/P0)
def fit(t,f,P=P0,x0=(0.,.17,.5,.05,.7),l3=None,U=(.25,.3),ex=120/86400,T=T42):
    X=np.array([.0005,.01,.05,.01,.05]+([.03] if l3 is not None else []))
    h=lambda q:np.r_[(model([T+q[0]*X[0],P,q[1]*X[1],abs(q[2]*X[2]),abs(q[3]*X[3]),q[4]*X[4]]+([q[5]*X[5]] if l3 is not None else []),t,U,ex=ex)-f)/SIG,((q[2]*X[2]-.6)/.6 if l3 is None else (q[5]*X[5]-l3)/.02)]
    best=None
    for k0,c0 in ((.45,.03),(.6,.07),(.8,.11)):
        r=least_squares(h,np.r_[x0[0],x0[1],k0,c0,x0[4]]/X[:5] if l3 is None else np.r_[x0[0],x0[1],k0,c0,x0[4],l3]/X,loss='soft_l1',diff_step=1e-3)
        if best is None or r.cost<best.cost: best=r
    q=best.x*X; q[2:4]=abs(q[2:4]); return q,2*best.cost
SIG=.004
t,f=load(42) if __name__=='__main__' or True else (0,0)
CY=np.round((t-T42)/P0*2).astype(int); uc=np.unique(CY)
def boot(s): r=np.random.default_rng(s); c=r.choice(uc,len(uc)); i=np.concatenate([np.where(CY==a)[0] for a in c]); return fit(t[i],f[i])[0]
def phys(q,K1,K2,P=P0):
    s,k,ci,J=q[1:5]; R1=s/(1+k); R2=k*R1; si=np.sqrt(1-ci**2); a=(K1+K2)*P*86400/(2*np.pi)/si/695700.; M=1.036149e-7*(K1+K2)**2*P/si**3; g=lambda m,r:4.438+np.log10(m)-2*np.log10(r); g2=np.log10(2*np.pi/(P*86400)*K1*1e5/(R2**2*si)); return M*K2,M*K1,R1*a,R2*a,np.degrees(np.arccos(ci)),J*k*k/(1+J*k*k),g2,g(M*K2,R1*a)
if __name__=='__main__':
    q,c=fit(t,f); print('S42: %d points, chi2 %.0f'%(len(t),c),'shift %.5f d, sum of radii/a %.4f, ratio %.3f, cos i %.4f, surface light ratio %.3f'%tuple(q))
    for ci in (0,.03,.06,.09,.12): 
        pass
    for U in ((.15,.3),(.4,.2)): print('other limb law',U,np.round(fit(t,f,U=U)[0],4))
    with Pool(9) as p: X=np.array(p.map(boot,range(72),chunksize=2))
    print('bootstrap over eclipses:',X.mean(0).round(4),X.std(0).round(4)); np.savetxt('boot.csv',X,delimiter=',',header='shift,sum,ratio,cosi,J',comments='',fmt='%.6f')
    r=np.random.default_rng(1); Z=np.array([phys(x_,r.normal(63.2,1.5),r.normal(109,5)) for x_ in X for _ in range(20)])
    for n,z in zip(('mass 1','mass 2','radius 1','radius 2','tilt','light share of star 2 (TESS)','log g star 2','log g star 1'),Z.T): print('%-30s %.3f  (%.3f to %.3f)'%(n,*np.percentile(z,[50,16,84])))
    for s,ex in ((43,600),(70,200),(71,200)):
        a,b=load(s); g=b>.8; print('S%d'%s,np.round(fit(a[g],b[g],l3=.15,ex=ex/86400,T=.9519+P0*np.round(a.mean()/P0))[0],4))
