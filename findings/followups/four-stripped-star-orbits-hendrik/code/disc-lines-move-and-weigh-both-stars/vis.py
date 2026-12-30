"""vis.py: second method. In each visit the star's own lines are taken away and the speed of what is left (the companion's lines) is measured by itself, with the average made from the other visits only. Then: does it move against the star?"""
import sys,numpy as np
from two import *
from boot import setup,LN
from multiprocessing import Pool
V=np.arange(-160,161,4.)
def go(a):
    s,i=a; F,x,H=setup(s); g=np.floor(F.t/2); keep=[k for k in range(len(F.D)) if g[k]!=g[i]]; A=Fit([F.D[k] for k in keep]); A.C=[F.C[k] for k in keep]; O=[]
    for kk in(0.,x[3],2*x[3]):   # template made with three assumed companion speeds, so that the template does not decide the answer
        _,c=A.cost(x[0]*H[keep],-kk*H[keep],True); t,wx,f,e,_,z=F.D[i]; m=np.zeros(len(wx),bool)
        for l in LN.values(): m|=abs(np.exp(wx)-l)<13
        r=f/F.C[i]-1-F.B(wx,x[0]*H[i])@c[:F.n]; y=[]
        for v in V: b=F.B(wx,v)@c[F.n:]; X=np.c_[b,np.ones(len(wx)),z][m]/e[m,None]; y0=r[m]/e[m]; p=np.linalg.lstsq(X,y0,rcond=None)[0]; y.append(((y0-X@p)**2).sum())
        y=np.array(y); j=int(np.clip(y.argmin(),1,len(V)-2)); d=y[j-1]-2*y[j]+y[j+1]; O.append((V[j]+4*.5*(y[j-1]-y[j+1])/d,4/np.sqrt(max(d/2,1e-6))*x[4]**.5))
    return i,F.t[i],H[i],x[0]*H[i],O
if __name__=='__main__':
    for s in sys.argv[1:] or ['SS406','LS1324','TYC6558']:
        n=len(load(s,'all')); x=np.load(f'x_{s}_all.npy')
        with Pool(9) as p: R=p.map(go,[(s,i) for i in range(n)],chunksize=2)
        H=np.array([r[2] for r in R]); t=np.array([r[1] for r in R]); g=np.floor(t/2); G=np.unique(g); rng=np.random.default_rng(3); out=[]
        for q in range(3):
            v=np.array([r[4][q][0] for r in R]); e=np.hypot([r[4][q][1] for r in R],4.); ok=(abs(v)<150)
            def fit(k):
                A=np.c_[np.ones(k.sum()),H[k]]; u=1/e[k]
                for _ in range(12): p=np.linalg.lstsq(A*u[:,None],v[k]*u,rcond=None)[0]; d=v[k]-A@p; sc=max(1.4826*np.median(abs(d)),3); u=1/e[k]/np.sqrt(1+(d/2/sc)**2)
                return p,sc
            p,sc=fit(ok); B=[]; 
            for _ in range(300):
                pick=rng.choice(G,len(G)); idx=np.concatenate([np.flatnonzero((g==u)&ok) for u in pick]); A=np.c_[np.ones(len(idx)),H[idx]]; u=1/e[idx]
                for _ in range(6): pp=np.linalg.lstsq(A*u[:,None],v[idx]*u,rcond=None)[0]; d=v[idx]-A@pp; u=1/e[idx]/np.sqrt(1+(d/2/sc)**2)
                B.append(-pp[1])
            sh=[]; y=v[ok]-p[0]
            for _ in range(500): hh=rng.permutation(H[ok]); sh.append(-np.sum(hh*y/e[ok]**2)/np.sum(hh*hh/e[ok]**2))
            out.append('K2 %.1f (16-84%% %.1f to %.1f) scatter %.1f, shuffled +-%.1f'%(-p[1],*np.percentile(B,[16,84]),sc,np.std(sh)))
            if q==1: np.savetxt(f'v_{s}.csv',np.c_[(t/x[2]-x[1])%1,[r[3] for r in R],v,e],delimiter=',',fmt='%.3f',header='phase,star,companion,error',comments='')
        print(s,n,'visits;',' | '.join('template %d km/s: %s'%(k,o) for k,o in zip((0,x[3],2*x[3]),out)),flush=True)
