"""Eclipse dates (143, TESS 2019-2025) and Gaia passes (78, 2014-2020) fitted together with one three-body motion. The view is edge-on."""
import numpy as np,pandas as pd,sys
import sky as S,sky2 as Q
from gaia_ecl import times,V,E
from scipy.optimize import least_squares
o=pd.read_csv('ent/eclipse_times.csv'); ec=[c for c in o.columns if 'err' in c.lower() or 'sig' in c.lower()][0]; tb=o.time_btjd.values; er=o[ec].values; A=(o.eclipse=='A').values
def et(v):
    T=times(v,t1=1450.,t2=4100.); r=np.empty(len(tb))
    for m,x in ((A,T[0]),(~A,T[1])): r[m]=[(u-x[np.argmin(abs(x-u))]) for u in tb[m]]
    return r/er
yy=S.d['y']; s,c,X0=S.s,S.c,S.X
def ga(v,inc,n=.03,wob=True,full=False):
    x,z=Q.path3(v); z=z*np.cos(np.radians(inc)); w=1/np.hypot(S.d['s'],n); Y=np.c_[X0,x*s-z*c,x*c+z*s] if wob else X0; p,C,r=S.wls(Y,w); return (p,C,r) if full else r
if __name__=='__main__':
    x0=np.r_[V,90.]; sc=np.r_[E,3.]
    f1=lambda q:np.r_[et(V+E*q[:9]),(q[9])]        # eclipses only
    f2=lambda q:np.r_[et(V+E*q[:9]),q[9],ga(V+E*q[:9],90+4*q[9])]
    a=least_squares(f1,np.zeros(10),diff_step=.02,x_scale=1.,max_nfev=12); e0=(et(V+E*a.x[:9])**2).sum(); g0=(ga(V+E*a.x[:9],90)**2).sum()
    # start at zero cannot give a relative step: use a shifted start
    best=None
    for st in (0.05,.5,-.5):
        q0=np.full(10,.05); q0[5]=st; q0[8]=st
        b=least_squares(f2,q0,diff_step=.05,max_nfev=25); best=b if best is None or b.cost<best.cost else best
    b=best; v=V+E*b.x[:9]; inc=90+4*b.x[9]; p,C,r=ga(v,inc,full=True); w=np.hypot(p[5],p[6]); u=p[5:7]/w
    print('eclipses alone: chi2 of dates %.1f, of Gaia %.1f'%(e0,g0)); print('together: chi2 of dates %.1f, of Gaia %.1f for 78 passes (no wobble at all: %.1f)'%((et(v)**2).sum(),(r**2).sum(),(ga(v,90,wob=False)**2).sum()))
    J=np.linalg.pinv(b.jac.T@b.jac); se=np.sqrt(np.diag(J))[:9]*E
    for n,a1,a2,a3 in zip(['P1','h1','k1','L1','q3','P2','h2','k2','L2'],V,v,se): print('  %s entry %.5f together %.5f +- %.5f'%(n,a1,a2,a3))
    print('view %.1f, wobble %.3f +- %.3f mas, parallax %.3f +- %.3f'%(inc,w,np.sqrt(u@C[5:7,5:7]@u),p[2],C[2,2]**.5)); np.save('both.npy',np.r_[v,inc,w,np.sqrt(u@C[5:7,5:7]@u),p[2],C[2,2]**.5])
