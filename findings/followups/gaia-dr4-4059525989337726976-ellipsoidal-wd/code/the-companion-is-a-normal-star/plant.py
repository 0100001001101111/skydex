"""plant.py <n> <truth> <fit> <shift>: put the best compact (or star) model in place of the data, add the real scatter back, moved along by <shift>, and fit again.
Uses the fitted parameters stored by cmp.py --save."""
import sys;n,tr,fit,sh=sys.argv[1:5];sys.argv=['con.py',n,tr,'--wave','--more']+sys.argv[5:]
import con as C,numpy as np
from scipy.optimize import minimize
L=C.L;p=np.load(f'par_{n}_{tr}.npy');rng=np.random.default_rng(int(sh))
def mod(p,md):
    C.mode=md;q=np.array(p)
    if md=='compact':q[3]=.0101;q[4:7]=-5.9
    else:
        M2=C.mms(q);a=q[9]*(1+1/np.exp(q[0]))*L.P0/50.5788/np.sin(q[1]);q[3]=max(np.interp(M2,C.MSM,C.MSR)/a,.0101);T2=np.interp(M2,C.MSM,C.MST);q[4:7]=np.clip([np.log((np.exp(1.43878e7/z/C.T)-1)/(np.exp(1.43878e7/z/T2)-1)) for z in(510.,620.,775.)],-5.9,2.99)
    return L.model(q[:9])[0]
F=mod(p,tr)
for j,(x,y) in enumerate(L.GA):
    ph=((x-L.REF)/L.P0/(1+p[8])+L.PHR-p[7])%1;m=-2.5*np.log10(np.interp(ph,L.pg,F[C.BM[j]]));r=y-m;H=np.c_[[np.ones(len(ph))]+[g(2*np.pi*k*ph) for k in range(1,9) for g in(np.cos,np.sin)]].T
    r=r-H@np.linalg.lstsq(H,np.clip(r,-.1,.1),rcond=None)[0];L.GA[j]=(x,m+np.roll(r,len(r)//5*int(sh)))
f=lambda q:(lambda v:-2*v if np.isfinite(v) else 1e9)(C.lp(q)[0]);out={}
for md in('compact','ms'):
    C.mode=md;b=1e9
    for inc in(50,65,78,87):
        o=(1e9,p)
        for _ in range(40):
            q=np.r_[p[0]+rng.normal(0,.3),np.radians(inc),np.clip(p[2]+rng.normal(0,.05),.5,.99),p[3:7],0,p[8],L.K];v=f(q)
            if v<o[0]:o=(v,q)
        b=min(b,minimize(f,o[1],method='Nelder-Mead',options=dict(maxiter=350,adaptive=True)).fun)
    out[md]=b
print(L.i,'planted',tr,'shift',sh,'chi2 compact %.1f, star %.1f, star better by %.1f'%(out['compact'],out['ms'],out['compact']-out['ms']))
