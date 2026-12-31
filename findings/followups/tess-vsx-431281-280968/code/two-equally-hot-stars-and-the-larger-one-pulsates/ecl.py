"""Two round limb-darkened stars on a stretched orbit; depth scale free per eclipse event (unknown extra light), so shapes, lengths and the depth ratio carry the fit."""
import numpy as np,sys
from scipy.optimize import least_squares
from multiprocessing import Pool
x_,wg=np.polynomial.legendre.leggauss(30)
def blocked(d,R,r,u1,u2):
    q=(x_+1)/2; rr=R*np.sin(q*np.pi/2); w=wg/2*np.pi/2*R*np.cos(q*np.pi/2); mu=np.sqrt(np.clip(1-(rr/R)**2,0,1)); I=1-u1*(1-mu)-u2*(1-mu)**2; d=np.maximum(np.asarray(d)[:,None],1e-9); c=(rr**2+d**2-r*r)/(2*rr*d+1e-15); return (np.arccos(np.clip(c,-1,1))*(2*rr*I*w)).sum(1)/(np.pi*R*R*(1-u1/3-u2/6))
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi; E=M+e*np.sin(M)
    for _ in range(25): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def geom(t,T,P,h,k,ci):
    """h=e cos w, k=e sin w (w of star 1); T = time of the primary eclipse (star 1 behind). returns distance on the sky, and which star is in front"""
    e=np.hypot(h,k); w=np.arctan2(k,h); f0=np.pi/2-w; E0=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f0/2)); M0=E0-e*np.sin(E0); E=kep(M0+2*np.pi*(t-T)/P,e); f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); r=1-e*np.cos(E); si=np.sqrt(1-ci*ci); return r*np.sqrt(1-(np.sin(f+w)*si)**2),np.sin(f+w)>0
def flux(t,p,U,ex):
    T,P,h,k,s,q,ci,L2=p; R1=s/(1+q); R2=q*R1; out=0
    for o in(-.33,0,.33):
        d,a=geom(t+o*ex,T,P,h,k,ci); m=np.zeros(len(t)); g=a&(d<s); m[g]=-(1-L2)*blocked(d[g],R1,R2,*U); g=~a&(d<s); m[g]=-L2*blocked(d[g],R2,R1,*U); out=out+m/3
    return out
D=np.loadtxt('win.csv',delimiter=',',skiprows=1); ty=D[:,2].astype(int); ev=D[:,1]*10+ty; se=D[:,0]; t,y,e,ex=D[:,3],D[:,4],D[:,5],D[:,6]; SE=np.unique(se); EV=np.unique(ev)
X=np.array([.003,1e-5,.003,.02,.003,.03,.01,.01])
def res(v,U,t=t,y=y,e=e,ex=ex,se=se,ev=ev):
    p=v*X; m=flux(t,p,U,ex); r=np.zeros(len(t))
    # one light scale per sector (both eclipses share it), level and slope per event
    for s in np.unique(se):
        g=se==s; cols=[m[g]]
        for q in np.unique(ev[g]): z=(ev[g]==q)*1.; cols+=[z,z*(t[g]-t[g][ev[g]==q].mean())]
        A=np.array(cols).T/e[g][:,None]; b=np.linalg.lstsq(A,y[g]/e[g],rcond=None)[0]; r[g]=y[g]/e[g]-A@b
    return r
def jac(v,*a):
    f=res(v,*a); return np.array([(res(v+h,*a)-res(v-h,*a))/.1 for h in np.eye(8)*.05]).T
def fit(U=(.35,.25),d=None,x0=None):
    best=None
    for q0,k0 in(((.48,.0),(.48,.15),(.6,-.1)) if x0 is None else ((None,None),)):
        v0=np.array([3053.944,21.199533,-.36,k0,.14,q0,.005,.2])/X if x0 is None else x0/X; r=least_squares(res,v0,args=(U,)+(d or ()),loss='soft_l1',jac=jac,x_scale=1.)
        if best is None or r.cost<best.cost: best=r
    return best.x*X,2*best.cost
def boot(s): r=np.random.default_rng(s); c=r.choice(EV,len(EV)); i=[np.where(ev==a)[0] for a in c]; I=np.concatenate(i); E=np.concatenate([np.full(len(a),n) for n,a in enumerate(i)]); return fit(d=(t[I],y[I],e[I],ex[I],se[I],E),x0=P0)[0]
if __name__=='__main__':
    P0,c=fit(); nm='T P ecosw esinw sum ratio cosi L2'.split(); print('points',len(t),'chi2 %.0f'%c); print(dict(zip(nm,P0.round(5))),'e %.3f w %.1f'%(np.hypot(*P0[2:4]),np.degrees(np.arctan2(P0[3],P0[2]))))
    for U in((.2,.3),(.5,.2)): p,c=fit(U); print('limb',U,'chi2 %.0f'%c,p[2:].round(4))
    with Pool(9) as pl: B=np.array(pl.map(boot,range(45),chunksize=2))
    print('bootstrap',dict(zip(nm,B.std(0).round(5)))); np.savetxt('boot.csv',B,delimiter=',',header=','.join(nm),comments='',fmt='%.7f'); np.savetxt('best.csv',P0[None],delimiter=',',header=','.join(nm),comments='',fmt='%.7f')
