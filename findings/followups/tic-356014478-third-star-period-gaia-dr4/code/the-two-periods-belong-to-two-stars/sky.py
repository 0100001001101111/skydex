"""Does either star move on the sky at 328.6 or 248.4 days? Own fit of Gaia DR4 single passes, with planted orbits."""
import numpy as np
from ap import load,base
for nm,s in (('TIC star',1636535307469148544),('neighbour',1636535307469149056)):
    D=load(s); X=base(D); t=D[:,0]*365.25; S,C=X[:,0],X[:,1]; y=D[:,3]
    def z(P,e=False): a=2*np.pi*t/P; return np.c_[S*np.cos(a),S*np.sin(a),C*np.cos(a),C*np.sin(a)]
    def fit(M,y,n):
        w=1/np.hypot(D[:,4],n); A=M*w[:,None]; p=np.linalg.lstsq(A,y*w,rcond=None)[0]; r=(y-M@p)*w; return p,(r@r),r
    def size(p): 
        M=np.array([[p[0],p[1]],[p[2],p[3]]]); return np.linalg.svd(M)[1][0]
    F=np.arange(1/1500,1/20,1/12000); n=.05
    c0=fit(X,y,n)[1]; R=np.array([fit(np.c_[X,z(1/f)],y,n)[1] for f in F]); i=R.argmin(); print(nm,'passes',len(D),'chi2 straight path %.0f; best period %.1f d chi2 %.0f'%(c0,1/F[i],R[i]))
    M0=X if nm=='neighbour' else np.c_[X,z(248.4),z(124.2)]
    for P in (328.6,248.4):
        if nm=='TIC star' and P==248.4: p,c,_=fit(np.c_[X,z(P)],y,n); print('   %.1f d: size %.3f mas, chi2 %.0f'%(P,size(p[5:]),c)); continue
        b=fit(M0,y,n)[1]; p,c,_=fit(np.c_[M0,z(P)],y,n); rng=np.random.default_rng(1); res=y-M0@fit(M0,y,n)[0]
        ok=None
        for A in (.03,.05,.07,.1,.15,.2,.3):
            g=[]; 
            for _ in range(200): 
                a=2*np.pi*t/P+rng.uniform(0,6.28); th=rng.uniform(0,np.pi); ci=rng.uniform(0,1); u,v=A*np.cos(a),A*ci*np.sin(a); yy=M0@fit(M0,y,n)[0]+rng.permutation(res)+S*(u*np.cos(th)-v*np.sin(th))+C*(u*np.sin(th)+v*np.cos(th)); g.append(size(fit(np.c_[M0,z(P)],yy,n)[0][-4:])>size(p[-4:]))
            if np.mean(g)>.997: ok=A; break
        print('   %.1f d: size %.3f mas, chi2 %.0f -> %.0f; planted orbits of %s mas always look larger than that'%(P,size(p[-4:]),b,c,ok))
