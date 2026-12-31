"""Same spectra with a pattern of known lines: calcium triplet and hydrogen (Paschen 12-17), strengths free, one common mean speed; swing of the brighter star, then of both."""
from sb import *
from multiprocessing import Pool
A2V=1.000274; CA=[8498.02,8542.09,8662.14]; HY=[8750.47,8665.02,8598.39,8545.38,8502.48,8467.25]; W0=np.array([np.log(l*A2V/8580.)*C for l in CA+HY])
def cols(x,g,sc,sh):
    a=[np.exp(-.5*((x-W0[i]-g)/sc)**2) for i in range(3)]; b=[1/(1+((x-W0[3+i]-g)/sh)**2) for i in range(6)]; return a+[sum(b)]
def chi(v,vs,fs,use=None,Y=None,out=False):
    g,sc,sh=v; N=0; b=0; yy=0
    for j,d in enumerate(D):
        if use is not None and not use[j]: continue
        M=0
        for f,V in zip(fs,vs): M=M+f*np.array(cols(d[1]-V[j],g,sc,sh)).T
        Q=QS[j]; y=(d[2] if Y is None else Y[j])-1; y=y-Q@(Q.T@y); M=M-Q@(Q.T@M); w=1/SG[j]**2; N=N+w*M.T@M; b=b+w*M.T@y; yy+=w*y@y
    q=np.linalg.solve(N+1e-6*np.eye(len(N)),b); return (yy-b@q,q,yy,N) if out else yy-b@q
if __name__=='__main__':
    from scipy.optimize import minimize
    print(len(D),'spectra'); best=None
    for g in(-20,20,60):
        for sc in(25,60,120):
            r=minimize(lambda v:chi((v[0]*50,abs(v[1])*50,abs(v[2])*300),[40*SI],[1.]),[g/50,sc/50,1.],method='Nelder-Mead',options=dict(maxiter=250,xatol=.01,fatol=.05)); 
            if best is None or r.fun<best.fun: best=r
    v=(best.x[0]*50,abs(best.x[1])*50,abs(best.x[2])*300); c,q,yy,N=chi(v,[40*SI],[1.],out=True); print('mean speed %.0f, widths %.0f %.0f; line strengths %s +- %s; gain of the lines %.1f'%(*v,q.round(3),(np.diag(np.linalg.inv(N))**.5).round(3),yy-c))
    def prof(K,S=SI): r=minimize(lambda u:chi((u[0]*50,abs(u[1])*50,abs(u[2])*300),[K*S],[1.]),best.x,method='Nelder-Mead',options=dict(maxiter=120,xatol=.02,fatol=.1)); return r.fun
    ks=np.arange(-120,161,20.); 
    with Pool(9) as p: L=np.array(p.map(prof,ks))
    print('swing profile (chi2 above best):',[(int(k),round(l-L.min(),1)) for k,l in zip(ks,L)])
    r=[(chi(v,[K1*SI,-K2*SI],[1-f,f]),K1,K2,f) for K1 in range(20,101,10) for K2 in range(20,121,10) for f in(.18,)]; print('two stars best',min(r),'one star at this pattern',min(chi(v,[K*SI],[1.]) for K in range(0,120,5)))
