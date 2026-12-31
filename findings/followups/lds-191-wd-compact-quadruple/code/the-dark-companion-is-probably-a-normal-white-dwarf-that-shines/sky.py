"""Own orbit from the 103 single Gaia passes: size, period, and how it stands against wrong periods"""
import numpy as np,red
from scipy.optimize import least_squares
d,n=red.load('gp/ast.csv'); s,c=np.sin(d['psi']),np.cos(d['psi']); X=np.c_[s,c,d['f'],s*d['t'],c*d['t']]; t=d['t']*365.25
def orb(P,e,T):
    M=2*np.pi*(t-T)/P; E=M+0
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    x,z=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); return np.c_[x*c,x*s,z*c,z*s]
def lin(P,e,T,n0=.12):
    Y=np.c_[X,orb(P,e,T)] if P else X; w=1/np.hypot(d['s'],n0); A=Y*w[:,None]; C=np.linalg.inv(A.T@A); p=C@(A.T@(d['y']*w)); return p,C,(d['y']-Y@p)*w
if __name__=='__main__':
    print('passes',len(t)); g=np.exp(np.linspace(np.log(60),np.log(4000),900)); x=np.array([(lin(P,0,0)[2]**2).sum() for P in g]); print('no orbit chi2 %.0f; best round orbit %.0f at %.0f d; next best away from it %.0f'%((lin(0,0,0)[2]**2).sum(),x.min(),g[x.argmin()],x[abs(np.log(g/g[x.argmin()]))>.25].min()))
    n0=.12
    for _ in range(8):
        o=min((least_squares(lambda q:lin(q[0],min(abs(q[1]),.9),q[2],n0)[2],[1420,.03,T],x_scale=[10,.02,50]) for T in (-500,0,260,600)),key=lambda q:q.cost); n0*=np.sqrt(2*o.cost/(len(t)-12))
    P,e,T=o.x; J=np.linalg.inv(o.jac.T@o.jac); 
    def size(p): A,B,F,G=p[5:9]; u=(A*A+B*B+F*F+G*G)/2; v=A*G-B*F; return np.sqrt(u+np.sqrt(u*u-v*v))
    p,C,r=lin(P,abs(e),T,n0); g=np.random.default_rng(1); q=g.multivariate_normal(p,C,4000); a=np.array([size(z) for z in q]); print('P %.1f+-%.1f e %.3f+-%.3f, size %.3f+-%.3f mas, parallax %.3f+-%.3f, extra noise %.3f; size in AU %.4f+-%.4f'%(P,J[0,0]**.5,abs(e),J[1,1]**.5,size(p),a.std(),p[2],C[2,2]**.5,n0,np.median(a/q[:,2]),np.std(a/q[:,2])))
