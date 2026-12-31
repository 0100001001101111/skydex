"""Eclipse times with a third star: light travel + the third star's pull on the pair (flat system, round inner orbit; Rappaport et al. 2013, Borkovits et al. 2015)."""
import numpy as np,sys
from scipy.optimize import least_squares
from who import P
for kind in ('TARS','QLP'):
    O=np.genfromtxt(f'times_{kind}.csv',delimiter=','); e,s,tm,er=O[:,0],O[:,1],O[:,2]*1440,O[:,3]
    if kind=='QLP': k=~np.isin(s,(14,15,80)); e,s,tm,er=e[k],s[k],tm[k],er[k]
    X=np.c_[np.ones(len(e)),e,e%2]; t=O[:,2] if kind=='TARS' else tm/1440
    def kep(M,ec):
        E=M+ec*np.sin(M)
        for _ in range(40): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
        return 2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))
    def delay(P2,ec,w,tau,m3,mp,parts=3):
        l=2*np.pi*(t-tau)/P2; l=(l+np.pi)%(2*np.pi)-np.pi; v=kep(l,ec); M=m3+mp; a=(M*(P2/365.25)**2)**(1/3)*m3/M*8.3168
        L=-a*(1-ec**2)*np.sin(v+w)/(1+ec*np.cos(v)); D=3/(2*np.pi)*m3/M*(P*P/P2*1440)*(1-ec**2)**-1.5*(v-l+ec*np.sin(v)); return (L if parts&1 else 0)+(D if parts&2 else 0)
    def go(mp,parts=3,J=0.,m3=None):
        w0=1/np.hypot(er,J)
        def r(p): d=tm-delay(p[0],p[1],p[2],p[3],np.exp(p[4]),mp,parts); c=np.linalg.lstsq(X*w0[:,None],d*w0,rcond=None)[0]; return (d-X@c)*w0
        lo,hi=(-3,7) if m3 is None else (np.log(m3)-1e-4,np.log(m3)+1e-4); b=None
        for w in np.arange(0,2*np.pi,np.pi/3):
            for tau in np.arange(0,328,55):
                o=least_squares(r,[329,.2,w,2700+tau,(np.log(.7) if m3 is None else np.log(m3))],bounds=([300,0,-10,2000,lo],[360,.8,17,3600,hi]),x_scale=[1,.1,1,30,.3],loss='soft_l1',f_scale=2)
                if b is None or o.cost<b.cost: b=o
        C=np.linalg.inv(b.jac.T@b.jac); return b,np.sqrt(np.diag(C)),(r(b.x)**2).sum()
    print(kind,len(e),'eclipses')
    for mp in (1.0,): b,E,c=go(mp); print('  pair %.1f Suns: third star %.2f Suns (x/÷ %.2f), period %.1f+-%.1f d, e %.3f+-%.3f, chi2 %.0f; size of the light-travel part %.1f min'%(mp,np.exp(b.x[4]),np.exp(E[4]),b.x[0],E[0],b.x[1],E[1],c,np.ptp(delay(*b.x[:4],np.exp(b.x[4]),mp,1))/2))
    for m3 in (.2,.3,.5,.7,.9,1.2,3,10):
        b,E,c=go(1.0,m3=m3); print('  pair 1.0, third star held at %.1f Suns: chi2 %.0f, e %.2f, period %.1f, light-travel part %.1f min'%(m3,c,b.x[1],b.x[0],np.ptp(delay(*b.x[:4],m3,1.0,1))/2))
    b,E,c=go(1.0,1); print('  light travel only: third body %.0f Suns, e %.2f, chi2 %.0f'%(np.exp(b.x[4]),b.x[1],c))
    if kind=='TARS':
        b,E,c=go(1.0,m3=.7); d=delay(*b.x[:4],np.exp(b.x[4]),1.0); cc=np.linalg.lstsq(X/er[:,None],(tm-d)/er,rcond=None)[0]; np.savetxt('params.txt',np.r_[b.x,cc]); ph=((t-b.x[3])/b.x[0])%1; y=tm-X@cc; np.savetxt('p_times.csv',np.c_[ph,y][np.abs(y)<90],delimiter=',',fmt='%.4f',header='x,y',comments=''); i=np.argsort(ph)[::5]; np.savetxt('p_model.csv',np.c_[ph[i],d[i]],delimiter=',',fmt='%.4f',header='x,y',comments='')
