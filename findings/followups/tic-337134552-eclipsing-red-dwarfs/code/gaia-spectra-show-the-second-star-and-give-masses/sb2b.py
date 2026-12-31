"""Best swings of both stars and light share of the second; planted spectra; spectra left out; wrong clocks."""
from sb2 import *
from scipy.optimize import minimize
from multiprocessing import Pool
import time
z0=0*t
def one(Y=None,use=None,S=SI):
    L=[(fit([k*S],[1.],Y=Y,use=use),k) for k in np.arange(52,77,3.)]; i=min(max(min(range(len(L)),key=lambda i:L[i][0]),1),len(L)-2); x=[L[j][1] for j in (i-1,i,i+1)]; a,b,c=np.polyfit(x,[L[j][0] for j in (i-1,i,i+1)],2); v=-b/2/a if a>0 else 1e9; return (c-b*b/4/a,v) if x[0]<=v<=x[2] else min(L)
GK=np.arange(80,201,15.)
def best(Y=None,use=None,S=SI,refine=False,f3=0.):
    ex=([z0] if f3 else [],[f3] if f3 else []); h=lambda q:fit([q[0]*S,-q[1]*S]+ex[0],[1-q[2]-f3,q[2]]+ex[1],Y=Y,use=use)
    c1,k1=one(Y,use,S) if not f3 else (min(fit([k*S,z0],[1-f3,f3],Y=Y,use=use) for k in (60,63,66)),63.)
    L=[(h((k1+d,k,f)),k1+d,k,f) for d in (0,4) for k in GK for f in (.12,.25)]; m=min(L)
    if refine: s=minimize(h,m[1:],method='Nelder-Mead',options=dict(xatol=.2,fatol=.1,maxiter=150,initial_simplex=[m[1:],(m[1]+3,m[2],m[3]),(m[1],m[2]+10,m[3]),(m[1],m[2],m[3]+.06)])); m=(s.fun,*s.x)
    return c1-m[0],m[1],m[2],m[3],k1
B=best(refine=True); vv=([B[1]*SI,-B[2]*SI],[1-B[3],B[3]]); T0=fit(*vv,full=True)[1]; Ts=fit([B[4]*SI],[1.],full=True)[1]
RES=[d[2]-1-(vv[1][0]*interp(d[1]-vv[0][0][j])+vv[1][1]*interp(d[1]-vv[0][1][j]))@T0 for j,d in enumerate(D)]; RES=[r-QS[j]@(QS[j].T@r) for j,r in enumerate(RES)]
def plant(a):
    kind,s=a; r=np.random.default_rng(s); q=r.permutation(len(D)); Y=[]
    for j,d in enumerate(D):
        n=np.interp(d[1],D[q[j]][1],RES[q[j]])*SG[j]/SG[q[j]]; m=interp(d[1]-B[4]*SI[j])@Ts if kind=='one' else (vv[1][0]*interp(d[1]-vv[0][0][j])+vv[1][1]*interp(d[1]-vv[0][1][j]))@T0; Y.append(1+m+n)
    return best(Y=Y,refine=kind=='two')
def prof(k): return k,c1_-min(fit([K1*SI,-k*SI],[1-f,f]) for K1 in (62,65,68,71) for f in (.08,.15,.22,.3))
c1_=one()[0]
def loo(j): u=np.ones(len(D),bool); u[j]=False; return best(use=u,refine=True)
if __name__=='__main__':
    t1=time.time(); print('best: gain %.1f K1 %.1f K2 %.1f light share of the second %.3f (one-star K1 %.1f)'%B,flush=True)
    with Pool(9) as p:
        print('profile in K2:',[(int(k),round(g,1)) for k,g in p.map(prof,np.arange(-240,241,20.))],flush=True)
        print('with 15%% still light:',np.round(best(f3=.15,refine=True),2),flush=True)
        L=np.array(p.map(loo,range(len(D)),chunksize=1)); print('one spectrum left out: K1 %.1f..%.1f K2 %.1f..%.1f gain %.1f..%.1f'%tuple(v for i in (1,2,0) for v in (L[:,i].min(),L[:,i].max())),flush=True)
        X=np.array(p.map(plant,[('one',s) for s in range(100)],chunksize=2)); print('planted single star: gain middle %.1f, 95%% %.1f, largest %.1f; %d of 100 reach the real gain'%(np.median(X[:,0]),np.percentile(X[:,0],95),X[:,0].max(),(X[:,0]>=B[0]).sum()),'%.0f s'%(time.time()-t1),flush=True)
        X=np.array(p.map(plant,[('two',s) for s in range(36)],chunksize=1)); print('planted pair: K1 %.1f +- %.1f K2 %.1f +- %.1f share %.2f +- %.2f gain %.0f +- %.0f'%tuple(v for i in (1,2,3,0) for v in (X[:,i].mean(),X[:,i].std())),'middle K2 %.1f, 68%% %.1f..%.1f'%tuple(np.percentile(X[:,2],[50,16,84])))
