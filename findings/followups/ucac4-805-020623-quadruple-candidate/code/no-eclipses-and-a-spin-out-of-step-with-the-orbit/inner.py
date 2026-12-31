"""Speeds of A: inner orbit. Then the size and tilt of the same orbit in the Gaia positions, on top of a slow curve."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
from red import load
R=pd.read_csv('gp/rv.csv'); R=R[np.isfinite(R.radial_velocity)&(R.radial_velocity_error<9)]; T0=2457936.875; t=R.obs_time_rv.values+2455197.5-T0; v=R.radial_velocity.values; s=R.radial_velocity_error.values
def kep(t,P,tp,e,w):
    M=2*np.pi*(t-tp)/P; E=M+e*np.sin(M)
    for _ in range(15): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w)+e*np.cos(w),E
def m(q,t): P,tp,h,k,K,g=q[:6]; return g+K*kep(t,P,tp,np.hypot(h,k),np.arctan2(k,h))[0]+(q[6]*t/365.25 if len(q)>6 else 0)
def rvfit(slope=False,circ=False):
    x0=[4.25881,-.957,-.047,-.036,46.6,-61.5]+([0.] if slope else [])
    if circ: 
        g=lambda q:(m([q[0],q[1],1e-9,0,q[2],q[3]],t)-v)/s; b=min((least_squares(g,[4.25881,a,46.6,-61.5],x_scale=[1e-4,.1,1,1]) for a in np.arange(0,4.2,.7)),key=lambda r:r.cost); return b.x,2*b.cost,None
    r=least_squares(lambda q:(m(q,t)-v)/s,x0,x_scale=[1e-4,.1,.02,.02,1,1]+([.3] if slope else [])); return r.x,2*r.cost,np.linalg.inv(r.jac.T@r.jac)
d,nc=load('gp/ast.csv'); tb=d['t']*365.25; psi=d['psi']; S,C=np.sin(psi),np.cos(psi)
def sky(q,JIT=.02,order=5,Pfake=None,outer=None):
    P,tp,h,k=q[:4]; P=Pfake or P; e,w=np.hypot(h,k),np.arctan2(k,h); _,E=kep(tb,P,tp,e,w); X=np.cos(E)-e; Y=np.sqrt(1-e*e)*np.sin(E); x=tb/900; cols=[S,C,d['f']]+[z*x**n for n in range(1,order+1) for z in (S,C)]; B=np.array(cols).T; A=np.c_[B,X*C,X*S,Y*C,Y*S]; wt=1/np.hypot(d['s'],JIT); k_=np.ones(len(wt),bool)
    for _ in range(6): b=np.linalg.lstsq(A[k_]*wt[k_,None],d['y'][k_]*wt[k_],rcond=None)[0]; r=(d['y']-A@b)*wt; k_=abs(r)<4.5*max(1,1.4826*np.median(abs(r)))
    c=(r[k_]**2).sum(); b0=np.linalg.lstsq(B[k_]*wt[k_,None],d['y'][k_]*wt[k_],rcond=None)[0]; c0=(((d['y']-B@b0)*wt)[k_]**2).sum(); n=k_.sum(); return b,np.linalg.inv((A[k_]*wt[k_,None]).T@(A[k_]*wt[k_,None]))*max(1,c/(n-A.shape[1])),c,c0,n
def constrained(q,i,W,a,order=5,JIT=.02,ret=False):
    """photocentre of A on the speed orbit: tilt i, node W, size a"""
    P,tp,h,k=q[:4]; e,w=np.hypot(h,k),np.arctan2(k,h); _,E=kep(tb,P,tp,e,w); X=np.cos(E)-e; Y=np.sqrt(1-e*e)*np.sin(E); cw,sw,cW,sW,ci=np.cos(w),np.sin(w),np.cos(W),np.sin(W),np.cos(i); A_=cw*cW-sw*sW*ci; B_=cw*sW+sw*cW*ci; F_=-sw*cW-cw*sW*ci; G_=-sw*sW+cw*cW*ci; return a*((B_*X+G_*Y)*S+(A_*X+F_*Y)*C)
if __name__=='__main__':
    q,c,Cv=rvfit(); e=np.sqrt(np.diag(Cv)); print('speeds',len(t),'chi2 %.1f'%c,'P %.5f+-%.5f K %.2f+-%.2f e %.3f'%(q[0],e[0],q[4],e[4],np.hypot(q[2],q[3])),'round orbit chi2 %.1f'%rvfit(circ=True)[1]); qs,cs,Cs=rvfit(True); print('slope %.2f +- %.2f km/s per year, chi2 %.1f'%(qs[6],Cs[6,6]**.5,cs))
    print('passes',len(tb),'typical error',np.median(d['s']).round(3))
    for o in (1,2,3,4,5,6): b,Cb,c1,c0,n=sky(q,order=o); print('slow curve order',o,'chi2 with/without inner orbit %.1f %.1f n %d'%(c1,c0,n),'parallax %.3f'%b[2],'inner numbers',b[-4:].round(3),'+-',np.sqrt(np.diag(Cb))[-4:].round(3))
    G=[]; 
    for P in [p_ for p_ in np.linspace(3.2,5.6,400) if abs(p_-q[0])>.02]: x=sky(q,Pfake=P); G.append(x[3]-x[2])
    print('gain at the true period %.1f, %d wrong periods: 95%% %.1f largest %.1f'%(sky(q)[3]-sky(q)[2],len(G),np.percentile(G,95),max(G)))
    # tilt: size tied to the speeds, a = a1 sin i / sin i * (1 - light loss)
    for order in (4,5,6):
        x=tb/900; Bm=np.array([S,C,d['f']]+[z*x**n for n in range(1,order+1) for z in (S,C)]).T; wt=1/np.hypot(d['s'],.02); r0=sky(q,order=order); 
        Q=np.linalg.qr(Bm*wt[:,None])[0]; y=d['y']*wt; y=y-Q@(Q.T@y); o=[]; plx=6.19; a1=q[4]*q[0]/365.25/29.7847*np.sqrt(1-np.hypot(q[2],q[3])**2)*plx
        for i in np.arange(10,171,2.5):
            for W in np.arange(0,360,5):
                for loss in (0.,.055):
                    z=constrained(q,np.radians(i),np.radians(W),a1/np.sin(np.radians(i))*(1-loss))*wt; z=z-Q@(Q.T@z); o.append((((y-z)**2).sum(),i,W,loss))
        o=np.array(o); red=o[:,0].min()/(len(y)-Bm.shape[1]-2)
        for loss in (0.,.055): u=o[o[:,3]==loss]; pi=np.array([(np.exp(-(u[u[:,1]==i,0]-o[:,0].min())/2/max(1,red)).sum())*np.sin(np.radians(i)) for i in np.unique(u[:,1])]); I=np.unique(u[:,1]); cs_=np.cumsum(pi)/pi.sum(); b=u[u[:,0].argmin()]; print('order',order,'light loss',loss,'a1 sin i %.4f mas'%a1,'best tilt %.1f node %.0f chi2 %.1f (no orbit %.1f, reduced %.2f)'%(b[1],b[2],b[0],(y**2).sum(),red),'tilt 5/16/50/84/95%%',[I[np.searchsorted(cs_,p)] for p in (.05,.16,.5,.84,.95)])
