"""One orbit for the Gaia positions and the ground speeds. The tilt is measured in two ways:
A) size of the star's orbit (positions) and its speed swing (ground): sin(tilt) = K P sqrt(1-e^2) / (2 pi size); the shape on the sky is not used,
B) everything together, with the tilt held at the published value and free."""
import numpy as np,sys
from multiprocessing import Pool
from scipy.optimize import least_squares
from load import *
AU=149597870.7
def kep(t,P,e,f):
    M=2*np.pi*(t/P-f); M=(M+np.pi)%(2*np.pi)-np.pi; E=M+e*np.sin(M)
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
def rvshape(t,P,e,f,w): X,Y,E=kep(t,P,e,f); r=1-e*np.cos(E); c,s=X/r,Y/r; return c*np.cos(w)-s*np.sin(w)+e*np.cos(w)
class Star:
    def __init__(s,n,rv='ground'):
        s.n=n; s.t,s.y,s.s,s.q,s.pf=visits(n); s.sn,s.cs=np.sin(s.q),np.cos(s.q); s.ex=.082 if n=='HD 11131' else 0; s.s=np.hypot(s.s,s.ex)
        s.base=np.c_[s.sn,s.cs,s.t/365.25*s.sn,s.t/365.25*s.cs]
        g=[('Gaia',*x) for x in gaia(n)] if rv=='gaia' else ground(n); s.I=sorted({x[0] for x in g}); s.rt=np.array([x[1] for x in g]); s.rv=np.array([x[2] for x in g]); s.re=np.array([x[3] for x in g]); s.O=np.array([[x[0]==i for i in s.I] for x in g],float); s.j=0.
    def rvres(s,K,P,e,f,w):
        z=s.rv-K*rvshape(s.rt,P,e,f,w); S=np.hypot(s.re,s.j); c=np.linalg.lstsq(s.O/S[:,None],z/S,rcond=None)[0]; return (z-s.O@c)/S
    def rvfit(s):
        P0,e0=S[s.n][3:]; best=None
        for f in np.arange(0,1,.05):
            for e in (e0,):
                X=np.c_[rvshape(s.rt,P0,e,f,0),rvshape(s.rt,P0,e,f,-np.pi/2),s.O]; W=np.hypot(s.re,20); c=np.linalg.lstsq(X/W[:,None],s.rv/W,rcond=None)[0]; r=((s.rv-X@c)/W)@((s.rv-X@c)/W); K=np.hypot(c[0],c[1]); w=np.arctan2(-c[1],c[0]) if 1 else 0
                for w1 in (w,-w): 
                    q=(s.rvres(K,P0,e,f,w1)**2).sum()
                    if best is None or q<best[0]: best=(q,[K,P0,e,f,w1])
        for it in range(12):
            o=least_squares(lambda p:s.rvres(*p),best[1],x_scale=[50,10,.01,.01,.02],bounds=([1,P0*.8,0,-3,-20],[2e5,P0*1.25,.98,4,20])); dof=len(s.rt)-5-len(s.I); c=2*o.cost/dof; best=(0,o.x)
            if it==0 and c<1: break
            if abs(c-1)<.01: break
            s.j=np.sqrt(max(s.j**2+(c-1)*np.median(s.re**2+s.j**2),0))
        J=np.linalg.pinv(o.jac.T@o.jac); s.rx=o.x; s.rerr=np.sqrt(np.diag(J)); s.rcov=J; return o.x,s.rerr,2*o.cost,dof
    def ast(s,P,e,f,free=False):   # free Thiele-Innes: size of the orbit in mas, parallax, tilt
        X,Y,_=kep(s.t,P,e,f); D=np.c_[s.base,s.pf,X*s.cs,X*s.sn,Y*s.cs,Y*s.sn]; th=np.linalg.lstsq(D/s.s[:,None],s.y/s.s,rcond=None)[0]; r=(s.y-D@th)/s.s; A,B,F,G=th[5:]; u=(A*A+B*B+F*F+G*G)/2; v=A*G-B*F; a=np.sqrt(u+np.sqrt(max(u*u-v*v,0))); return r,a,th[4],np.degrees(np.arccos(np.clip(v/a**2,-1,1)))
    def res(s,p,i):   # joint; p=P,e,f,Om,w,a,plx
        P,e,f,Om,w,a,plx=p; X,Y,_=kep(s.t,P,e,f); ci=np.cos(i); cO,sO,cw,sw=np.cos(Om),np.sin(Om),np.cos(w),np.sin(w)
        A,B=cw*cO-sw*sO*ci,cw*sO+sw*cO*ci; F,G=-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci
        z=s.y-plx*s.pf-a*((A*X+F*Y)*s.cs+(B*X+G*Y)*s.sn); c=np.linalg.lstsq(s.base/s.s[:,None],z/s.s,rcond=None)[0]; K=2*np.pi*a/plx*AU*1e3*np.sin(i)/(P*86400*np.sqrt(1-e*e)); return np.r_[(z-s.base@c)/s.s,s.rvres(K,P,e,f,w)]
    def fit(s,i0,free,starts=None):
        P,e,f,w=s.rx[1:]; _,a,plx,_=s.ast(P,e,f); best=None
        for x0 in (starts or [[P,e,f,Om,w,a,plx] for Om in np.arange(0,2*np.pi,np.pi/4)]):
            if free: o=least_squares(lambda q:s.res(q[:7],q[7]),[*x0,i0],x_scale=[10,.01,.01,.3,.05,.5,.1,.05],max_nfev=80)
            else: o=least_squares(lambda q:s.res(q,i0),x0,x_scale=[10,.01,.01,.3,.05,.5,.1],max_nfev=80)
            if best is None or o.cost<best.cost: best=o
        return best
def run(n):
    s=Star(n); x,er,c,dof=s.rvfit(); K,P,e,f,w=x; out=['%s'%n,'  ground speeds %d: K %.1f +- %.1f m/s, P %.1f +- %.1f, e %.4f, chi2 %.0f/%d with extra error %.1f m/s'%(len(s.rt),K,er[0],P,er[1],e,c,dof,s.j)]
    # A: draw orbits from the speeds, size and parallax from the positions (noise redrawn)
    g=np.random.default_rng(1); D=g.multivariate_normal(x,s.rcov,1500); q=[]; r0,a0,p0,i0=s.ast(P,e,f); y0=s.y.copy()
    for d in D: s.y=y0+g.normal(0,s.s); _,a,pl,ii=s.ast(d[1],min(max(d[2],0),.97),d[3]); q.append((d[0]*d[1]*86400*np.sqrt(1-d[2]**2)/(2*np.pi*a/pl*AU*1e3),ii,a,pl))
    s.y=y0; q=np.array(q); si=K*P*86400*np.sqrt(1-e*e)/(2*np.pi*a0/p0*AU*1e3); sd=q[:,0].std(); pub,mi,pl=S[n][:3]; mir=pub>90; lab=lambda v:np.degrees(np.arcsin(np.clip(v,-1,1))); T=(lab(si),lab(si-sd),lab(si+sd)); T=[180-z for z in T] if mir else T; sp=np.sin(np.radians([pub,pub-mi,pub+pl])); es=max(abs(sp[1]-sp[0]),abs(sp[2]-sp[0]))
    out.append('  A) size %.3f +- %.3f mas, parallax %.3f: sin(tilt) %.4f +- %.4f -> tilt %.1f (%.1f to %.1f); published %.2f has sin %.4f: %.1f sigma apart; positions with this orbit chi2 %.0f/%d, own tilt %.1f'%(a0,q[:,2].std(),p0,si,sd,T[0],T[1],T[2],pub,sp[0],abs(si-sp[0])/np.hypot(sd,es),(r0**2).sum(),len(s.t)-9,i0))
    best=min((s.fit(np.radians(j),True) for j in (i0,180-i0)),key=lambda o:o.cost); J=np.linalg.pinv(best.jac.T@best.jac); it=np.degrees(best.x[7]); ie=np.degrees(np.sqrt(J[7,7])); it=np.degrees(np.arccos(np.cos(np.radians(it)))); 
    N=len(s.t); c0=2*best.cost; ca=(best.fun[:N]**2).sum(); held=min((s.fit(np.radians(j),False) for j in (pub,180-pub)),key=lambda o:o.cost); out.append('  B) together: tilt %.2f +- %.2f, chi2 positions %.0f (%d), speeds %.0f (%d); published tilt held: chi2 rises by %.0f (positions %.0f, speeds %.0f)'%(it,ie,ca,N,c0-ca,len(s.rt),2*held.cost-c0,(held.fun[:N]**2).sum(),(held.fun[N:]**2).sum()))
    tn=[]; st=None
    for j in np.linspace(it if (it>90)==(pub>90) else 180-it,pub,9): o=s.fit(np.radians(j if (it>90)==(pub>90) else 180-j),False,[list(best.x[:7])]+([st] if st else [])); st=list(o.x); tn.append(np.sqrt(max(2*o.cost-c0,0)+((j-pub)/(pl if it>pub else mi))**2))
    out.append('     with the published error included: %.1f sigma'%min(tn))
    h=Star(n,'gaia'); h.j=0; v=lambda K,w:h.rvres(K,P,e,f,w); X=np.c_[rvshape(h.rt,P,e,f,w),h.O]
    jj=0.
    for _ in range(40):
        W=np.hypot(h.re,jj); z=np.linalg.lstsq(X/W[:,None],h.rv/W,rcond=None)[0]; r=(h.rv-X@z)/W; g2=(np.abs(r)<4); c=(r[g2]**2).sum()/(g2.sum()-2)
        if c<=1.02: break
        jj=np.hypot(jj,.3*np.sqrt(c-1)*np.median(W))
    W=np.hypot(h.re,jj); Xg=X[g2]/W[g2][:,None]; z=np.linalg.lstsq(Xg,h.rv[g2]/W[g2],rcond=None)[0]; C=np.linalg.inv(Xg.T@Xg); out.append('  Gaia speeds with this orbit held: K %.0f +- %.0f m/s (%d of %d visits, extra error %.0f m/s); positions need %.0f at %.1f deg and %.0f at the published tilt'%(z[0],C[0,0]**.5,g2.sum(),len(h.rv),jj,K/si*np.sin(np.radians(it)),it,K/si*sp[0]))
    return '\n'.join(out)
if __name__=='__main__':
    with Pool(7) as p:
        for r in p.imap(run,S): print(r,flush=True)
