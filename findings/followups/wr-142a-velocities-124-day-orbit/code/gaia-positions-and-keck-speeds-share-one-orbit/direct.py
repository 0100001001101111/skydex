"""Speed swing fitted directly to all 45 Gaia spectra: F = level(x) * T - (c cos f + s sin f) T'. T = smoothed mean. Planted swings, shuffled dates, wrong periods."""
import numpy as np
from multiprocessing import Pool
from rvs import *
t,F,E=load();P0=124.42;T0=57912.
def pre(F,E,sm,deg,mask=None):
    k=np.ones(len(w),bool) if mask is None else mask;L=np.array([np.polyval(np.polyfit(X,F[j]/gf(np.median(F,0),sm*2),deg),X) for j in range(len(F))]);W2=1/E**2;m=(F*L*W2).sum(0)/(L*L*W2).sum(0);T=gf(m,sm);d=np.gradient(T,w)*w/C;a=[];b=[]
    for j in range(len(F)):
        A=np.c_[[T*X**q for q in range(deg+1)]].T;W=k/E[j];Q=np.linalg.qr(A*W[:,None])[0];y=F[j]*W;y=y-Q@(Q.T@y);g=-d*W*L[j];g=g-Q@(Q.T@g);a.append(g@y);b.append(g@g)
    a,b=np.array(a),np.array(b);return a/b,b**-.5
def fit(v,e,P=P0,t=t):
    f=2*np.pi*(t-T0)/P;A=np.c_[np.cos(f),np.sin(f),np.ones(len(t))];W=1/e;q=np.linalg.lstsq(A*W[:,None],v*W,rcond=None)[0];r=v-A@q;c=((r*W)**2).sum();a=v-np.average(v,weights=W**2);return np.hypot(q[0],q[1]),(np.arctan2(q[1],q[0])/2/np.pi)%1,((a*W)**2).sum()-c,c
CF=[(sm,deg,nm) for sm in(4,8,14) for deg in(1,2) for nm in('all','blue','red')];MK={'all':None,'blue':w<8570,'red':w>=8570}
def sim(a):
    seed,K,sm,deg,nm,jit=a;r=np.random.default_rng(seed);T=gf(np.median(F,0),6);G=[]
    for j in range(len(t)):
        v=K*np.cos(2*np.pi*((t[j]-T0)/P0-.31))+r.normal()*jit;L=np.polyval(np.polyfit(X,F[j]/T,2),X);G.append(np.interp(w/(1+v/C),w,T)*L+r.normal(size=len(w))*np.minimum(E[j],1)*SC)
    G=np.array(G);v,e=pre(G,np.where(E>5,E,E*SC),sm,deg,MK[nm]);return fit(v,e)
SC=1.
if __name__=='__main__':
    T=gf(np.median(F,0),6);rr=np.array([F[j]-T*np.polyval(np.polyfit(X,F[j]/T,2),X) for j in range(len(F))]);print('pixel scatter over stated error %.2f; neighbouring pixels correlated %.2f'%(1.48*np.median(abs(rr/E)),np.mean(rr[:,1:]*rr[:,:-1])/np.mean(rr**2)))
    with Pool(9) as p:
        for sm,deg,nm in CF:
            v,e=pre(F,E,sm,deg,MK[nm]);K,ph,g,c=fit(v,e);s=np.array(p.map(sim,[(i,40,sm,deg,nm,0) for i in range(60)]));z=np.array(p.map(sim,[(i,0,sm,deg,nm,0) for i in range(60)]));r=np.random.default_rng(2);sh=np.array([fit(v[i],e[i])[2] for i in (r.permutation(len(t)) for _ in range(5000))]);sc=s[:,0].mean()/40
            print('smooth %2d order %d %-4s: K %.0f phase %.2f gain %.1f, chi2 %.0f of 42; planted 40 -> %.0f +- %.0f, phase %.2f +- %.2f; planted 0 -> %.0f; corrected K %.0f; shuffled dates as good %.4f'%(sm,deg,nm,K,ph,g,c,s[:,0].mean(),s[:,0].std(),s[:,1].mean(),s[:,1].std(),z[:,0].mean(),K/sc,(sh>=g).mean()))
    v,e=pre(F,E,8,2);pp=np.arange(60,400,.0) if 0 else 1/np.arange(1/400,1/40,1/1866/6);g=np.array([fit(v,e,P)[2] for P in pp]);print('periods 40-400 d: gain at 124.4 d %.1f, best %.1f at %.1f d; share of periods better %.3f'%(fit(v,e)[2],g.max(),pp[g.argmax()],(g>fit(v,e)[2]).mean()));np.savetxt('speeds.csv',np.c_[t,v,e],fmt='%.3f',delimiter=',',header='mjd,km_s,error',comments='')
