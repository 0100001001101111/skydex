"""two.py <star>: orbit from the untouched pixels of all Gaia visits, with one or two moving spectra.
Each spectrum is a smooth curve (spline). Star: speed K1*h(t). Companion: speed -K2*h(t). K2 is scanned; K2=0 is a spectrum that stands still (gas between us and the star, or a very heavy companion)."""
import csv,sys,numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from rvs import table,N
C0=299792.458; ST={'SS406':(111.6,[]),'LS1324':(57.59,[]),'TYC6558':(48.17,[]),'TYC9028':(14.833,[])}
RNG={'all':(8475,8690),'noca':(8475,8690),'ca':(8485,8680)}
def load(s,part='all'):
    T=table(s); X={r['transit_id']:r for r in csv.DictReader(open('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+N[s]))}; O=[]
    for k,a in T.items():
        if k not in X or not X[k]['obs_time_rv']: continue
        l=a[:,0]; m=(l>8475)&(l<8690)&(a[:,2]>0)
        if part=='noca': m&=(abs(l-8498.02)>14)&(abs(l-8542.09)>14)&(abs(l-8662.14)>14)
        if part!='dust': m&=(abs(l-8621)>11)&(abs(l-8648.5)>5)   # dust bands between the stars and us
        x,f,e=np.log(l[m]),a[m,1],a[m,2]; z=(x-np.log(8580))*80; w=1/e
        p=np.polyfit(z,f,1,w=w); c=np.polyval(p,z); O.append((float(X[k]['obs_time_rv'])-1802.5,x,f/c,e/c,X[k]['radial_velocity'],z))
    return sorted(O,key=lambda o:o[0])
class Fit:
    def __init__(s,D,dk=25.):
        s.D=D; s.lo,s.hi=np.log(8468.),np.log(8697.); n=int((s.hi-s.lo)*C0/dk); s.kn=np.r_[[s.lo]*3,np.linspace(s.lo,s.hi,n+1),[s.hi]*3]; s.n=n+3; s.t=np.array([d[0] for d in D]); s.C=[np.ones(len(d[1])) for d in D]; s.jit=0.
    def B(s,x,v): return BSpline.design_matrix(np.clip(x-v/C0,s.lo,s.hi-1e-12),s.kn,3)
    def cost(s,v1,v2=None,out=False,ridge=1e-2):
        k=1 if v2 is None else 2; N=np.zeros((k*s.n,k*s.n)); b=np.zeros(k*s.n); yy=0
        for i,(t,x,f,e,_,z) in enumerate(s.D):
            w=(1/e)*s.C[i]; y=(f-s.C[i])/e; A=[s.B(x,v1[i]).multiply(w[:,None]).tocsr()]
            if k==2: A.append(s.B(x,v2[i]).multiply(w[:,None]).tocsr())
            for p in range(k):
                b[p*s.n:(p+1)*s.n]+=A[p].T@y
                for q in range(k): N[p*s.n:(p+1)*s.n,q*s.n:(q+1)*s.n]+=(A[p].T@A[q]).toarray()
            yy+=y@y
        N[np.diag_indices(len(N))]+=ridge*np.median(np.diag(N))+1e-6; c=cho_solve(cho_factor(N),b); chi=yy-b@c
        return (chi,c) if out else chi
    def cont(s,v1,v2=None):   # smooth level of each visit against the common model
        _,c=s.cost(v1,v2,True)
        for i,(t,x,f,e,_,z) in enumerate(s.D):
            m=1+s.B(x,v1[i])@c[:s.n]+(s.B(x,v2[i])@c[s.n:] if v2 is not None else 0); A=np.array([m,m*z,m*z*z]).T/e[:,None]; p=np.linalg.lstsq(A,f/e,rcond=None)[0]; s.C[i]=np.polyval(p[::-1],z)
def h(t,P,ph,e=0,w=0):
    M=2*np.pi*(t/P-ph)
    if e==0: return np.cos(M)
    E=M.copy()
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(nu+w)+e*np.cos(w)
def start(D,P0):   # first guess from Gaia's own speeds
    t=np.array([d[0] for d in D]); v=np.array([float(d[4] or 'nan') for d in D]); k=np.isfinite(v)&(abs(v)<200); t,v=t[k],v[k]; B=[]
    for P in P0*(1+np.linspace(-.006,.006,61)):
        w=2*np.pi*t/P; A=np.c_[np.ones(len(t)),np.cos(w),np.sin(w)]; u=np.ones(len(t))
        for _ in range(8): p=np.linalg.lstsq(A*u[:,None],v*u,rcond=None)[0]; r=v-A@p; u=1/np.sqrt(1+(r/6)**2)
        B.append((np.log1p((r/6)**2).sum(),P,np.hypot(p[1],p[2]),np.arctan2(p[2],p[1])/2/np.pi))
    return min(B)[1:]
def solve(F,x,k2,free=True,it=70):   # star and companion speeds, period and phase together
    P0=x[2]; f=lambda p:F.cost(p[0]*h(F.t,p[2]*P0,p[1]),-p[3]*h(F.t,p[2]*P0,p[1])); a=(x[0],x[1],1.,k2); r=minimize(f,a,method='Nelder-Mead',options=dict(maxiter=it,xatol=.02,fatol=.3,initial_simplex=[a,(a[0]+4,*a[1:]),(a[0],a[1]+.01,1,k2),(a[0],a[1],1.0007,k2),(a[0],a[1],1,k2+8)])); return r.fun,r.x[0],r.x[1],r.x[2]*P0,r.x[3]
if __name__=='__main__':
    s=sys.argv[1]; part=sys.argv[2] if len(sys.argv)>2 else 'all'; D=load(s,part); P,K,ph=start(D,ST[s][0]); F=Fit(D); t=F.t
    for _ in range(2): F.cont(K*h(t,P,ph),-20*h(t,P,ph))
    f1=lambda p:F.cost(p[0]*h(t,p[2]*P,p[1])); r=minimize(f1,[K,ph,1],method='Nelder-Mead',options=dict(maxiter=45,initial_simplex=[[K,ph,1],[K+4,ph,1],[K,ph+.01,1],[K,ph,1.0007]])); K,ph,q=r.x; P*=q; c1=r.fun; H=h(t,P,ph)
    npx=sum(len(d[1]) for d in D); K2=np.r_[-40,-20,-10,np.arange(0,61,6.),70,80,100,120]; y=np.array([F.cost(K*H,-k*H) for k in K2]); j=int(np.clip(y.argmin(),1,len(y)-2)); c2,K_,ph_,P_,k2=solve(F,(K,ph,P),K2[j]); sc=c2/npx
    print(s,part,'visits',len(D),'| one spectrum: K1 %.1f P %.3f | two: K1 %.1f K2 %.1f P %.3f phase %.4f chi2/pixel %.2f, gain %.0f (no motion of the second: %.0f)'%(K,P,K_,k2,P_,ph_,sc,(c1-c2)/sc,(c1-F.cost(K_*h(t,P_,ph_),0*t))/sc),'| masses x sin3i: star %.2f companion %.2f'%(1.036e-7*P_*(K_+k2)**2*k2,1.036e-7*P_*(K_+k2)**2*K_)); print('   gain by K2:',' '.join('%d:%.0f'%(a,(c1-b)/sc) for a,b in zip(K2,y)),flush=True)
    np.save(f'x_{s}_{part}.npy',np.array([K_,ph_,P_,k2,sc]))
