"""TIC 467407928: two sets of lines in 17 Gaia spectra? Star 1 moves -K1*s(t), star 2 +K2*s(t), s from the eclipse orbit (P 32.39 d).
Each star has its own free smooth line pattern. Control: same search with the orbit's clock moved."""
import sys,numpy as np
from multiprocessing import Pool
from scipy.interpolate import BSpline
from spec import V,T0
from speeds import shape
C0=299792.458; x0=np.log(8580.)
def load(sign):
    o=[]
    for t,b,a in V:
        m=(a[:,0]>8475)&(a[:,0]<8690); x=(np.log(a[m,0])-x0)*C0+sign*b; y=a[m,1].copy(); e=a[m,2].copy(); u=(x-x.mean())/2000; o.append((t,x,y,e,u))
    return o
step=40.; kn=np.arange(-4300,4300,step)
def basis(x): return BSpline.design_matrix(np.clip(x,kn[3]+1,kn[-4]-1),kn,3).toarray()
def chi(D,s,K1,K2,two=True,tilt=True,sm=3e-2):
    n=len(kn)-4; N=n*(2 if two else 1); A=np.zeros((N,N)); b=np.zeros(N); c=0; dof=0
    for (t,x,y,e,u),q in zip(D,s):
        B=basis(x+K1*q); 
        if two: B=np.c_[B,basis(x-K2*q)]
        w=1/e**2
        if tilt:   # free level and slope of each spectrum, taken out
            G=np.c_[np.ones(len(x)),u]*w[:,None]; H=np.linalg.inv(G.T@np.c_[np.ones(len(x)),u]); P=lambda M:M*w[:,None]-G@(H@(G.T@M))
            WB=P(B); Wy=P(y[:,None])[:,0]
        else: WB=B*w[:,None]; Wy=y*w
        A+=B.T@WB; b+=B.T@Wy; c+=y@Wy; dof+=len(x)-2
    d=np.diff(np.eye(n),2,axis=0); R=d.T@d*sm*np.trace(A)/N; RR=np.kron(np.eye(2 if two else 1),R)+np.eye(N)*1e-7*np.trace(A)/N
    z=np.linalg.solve(A+RR,b); return c-2*z@b+z@A@z+z@RR@z,dof
D=load(0)
def job(a): s,K1,K2=a; return chi(D,s,K1,K2)[0]
KS=np.arange(0,101,20)
if __name__=='__main__':
    t=np.array([d[0] for d in D]); print('wavelength frame: one fixed pattern, chi2 as given %.0f, with Gaia motion added %.0f, taken off %.0f (points %d)'%tuple([chi(load(g),t*0,0,0,False)[0] for g in (0,1,-1)]+[chi(D,t*0,0,0,False)[1]]))
    ec,es=map(float,sys.argv[1:3]); e=np.hypot(ec,es); w=np.arctan2(es,ec); P=32.39117
    s=shape(t,P,e,w); print('s(t)',s.round(2)); G=[(a,b) for a in KS for b in KS]
    with Pool(10) as p:
        c=np.array(p.map(job,[(s,a,b) for a,b in G],chunksize=1)).reshape(len(KS),-1); print('chi2 minus smallest; rows K1, columns K2',KS); print((c-c.min()).round(0).astype(int)); best=c[0,0]-c.min(); print('gain over no motion %.1f'%best)
        F=[f for f in np.arange(1,20)/20]; J=[(shape(t-f*P,P,e,w),a,b) for f in F for a,b in G]
        r=np.array(p.map(job,J,chunksize=8)).reshape(len(F),-1); g=r[:,0]-r.min(1); print('clock moved by 5% steps, gains:',g.round(0).astype(int),'as good as the real clock: %d of %d'%((g>=best).sum(),len(F)))
