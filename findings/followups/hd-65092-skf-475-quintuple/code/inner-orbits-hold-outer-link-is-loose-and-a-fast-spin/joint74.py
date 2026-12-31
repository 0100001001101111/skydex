"""HD 74783 A: positions and speeds fitted together. Tied: the speed swing follows from size and tilt (dark companion). Free: swing on its own."""
import numpy as np,pandas as pd,sys
from scipy.optimize import least_squares
from red import load
T0=2457936.875; R=pd.read_csv('gp/rv.csv'); t=R.obs_time_rv.values+2455197.5-T0; v=R.radial_velocity.values; s0=R.radial_velocity_error.values
d,nc=load('gp/ast.csv'); tb=d['t']*365.25; S,C=np.sin(d['psi']),np.cos(d['psi'])
def ecc(t,P,tp,e):
    M=(2*np.pi*(t-tp)/P+np.pi)%(2*np.pi)-np.pi; E=M+e*np.sin(M)/(1-np.sin(M+e)+np.sin(M))
    for _ in range(40): E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-.7,.7)
    return E
def rvc(t,P,tp,e,w): E=ecc(t,P,tp,e); f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w)+e*np.cos(w)
def K_of(a,i,P,e,plx): return a/plx*29.7847*np.sin(i)/(P/365.25)/np.sqrt(1-e*e)
X=np.array([5,1,.01,.1,.05,.1,.1,.1]); 
def model(q,tied):
    P,tp,e,w,W,i,a=q[:7]; E=ecc(tb,P,tp,e); x=np.cos(E)-e; y=np.sqrt(1-e*e)*np.sin(E); cw,sw,cW,sW,ci=np.cos(w),np.sin(w),np.cos(W),np.sin(W),np.cos(i); A=cw*cW-sw*sW*ci; B=cw*sW+sw*cW*ci; F=-sw*cW-cw*sW*ci; G=-sw*sW+cw*cW*ci; o=a*((B*x+G*y)*S+(A*x+F*y)*C)
    return o
BA=np.array([S,C,d['f'],tb/365.25*S,tb/365.25*C]).T
def fit(tied=True,ja=.025,jv=.35,ka=None,kv=None,q0=None,sg=1,useA=True,Kfix=None):
    wa=1/np.hypot(d['s'],ja); wa=wa*(1 if ka is None else ka); wv=1/np.hypot(s0,jv)*(1 if kv is None else kv); Q=np.linalg.qr(BA*wa[:,None])[0]; ya=d['y']*wa
    def res(q):
        q=q*X[:len(q)]; o=model(q,tied); r=ya-o*wa; r=r-Q@(Q.T@r); b=np.linalg.lstsq(BA*wa[:,None],ya-o*wa,rcond=None)[0]; h=rvc(t,*q[:4]); K=(K_of(q[6],q[5],q[0],q[2],b[2]) if tied else q[7]); g=(wv**2*(v-K*h)).sum()/(wv**2).sum(); return np.r_[r,(v-K*h-g)*wv]
    q0=np.array([1729.6,547.75,.8716,np.radians(273.4+(0 if sg>0 else 180)),np.radians(113.5+(0 if sg>0 else 180)),np.radians(158.5),7.41]+([] if tied else [1.5])) if q0 is None else q0
    r=least_squares(res,q0/X[:len(q0)],x_scale=1.); n=len(r.x); Cc=np.linalg.pinv(r.jac.T@r.jac)*np.outer(X[:n],X[:n]); q=r.x*X[:n]; o=model(q,tied); b=np.linalg.lstsq(BA*wa[:,None],ya-o*wa,rcond=None)[0]; return q,Cc,r.fun,b
def mass(a,plx,P,M1):
    z=a/plx/(P/365.25)**(2/3); m=.2
    for _ in range(60): m=z*(M1+m)**(2/3)
    return m
if __name__=='__main__':
    from astropy.time import Time
    print('passes',len(tb),'speeds',len(t),'median speed error %.2f'%np.median(s0),'speed days %.0f to %.0f'%(t.min(),t.max()))
    for sg in (1,-1):
        for tied in (True,False):
            q,Cc,f,b=fit(tied,sg=sg); na=len(tb); print('node',sg,'tied' if tied else 'free','chi2 positions %.1f speeds %.1f'%((f[:na]**2).sum(),(f[na:]**2).sum()),'worst position %.1f speed %.1f'%(abs(f[:na]).max(),abs(f[na:]).max())); e=np.sqrt(np.diag(Cc)); print('   P %.1f+-%.1f tp %.2f+-%.2f e %.4f+-%.4f w %.1f+-%.1f W %.1f i %.1f+-%.1f a %.3f+-%.3f'%(q[0],e[0],q[1],e[1],q[2],e[2],np.degrees(q[3]),np.degrees(e[3]),np.degrees(q[4]),np.degrees(q[5]),np.degrees(e[5]),q[6],e[6]),'plx %.3f'%b[2],'K from size %.2f'%K_of(q[6],q[5],q[0],q[2],b[2]),'' if tied else 'K free %.2f+-%.2f'%(q[7],e[7]),'M2 %.3f %.3f'%tuple(mass(q[6],b[2],q[0],m) for m in (1.1,1.25)))
    sr=v-np.median(v); o=np.argsort(t); near=abs((t-547.75+800)%1729.6-800)<150; print([(round(t[i]),round(v[i],2),round(s0[i],2)) for i in o if near[i]])
