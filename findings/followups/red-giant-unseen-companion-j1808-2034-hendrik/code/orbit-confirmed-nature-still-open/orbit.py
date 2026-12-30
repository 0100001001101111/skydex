# orbit of the giant straight from the untouched pixels of all Gaia visits: one smooth rest spectrum, each visit at the speed of the orbit
import csv,sys,numpy as np
from multiprocessing import Pool
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from rvs import table
S='4094164247651404928'; C0=299792.458; DK=30/C0
def load():
    T=table(S); X={r['transit_id']:r for r in csv.DictReader(open('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+S))}; O=[]
    for k,a in T.items():
        if k not in X or not X[k]['obs_time_rv']: continue
        x=np.log(a[:,0]); m=(a[:,0]>8475)&(a[:,0]<8690)&(a[:,2]>0); x,f,e=x[m],a[m,1],a[m,2]; z=(x-x.mean())*2/(x[-1]-x[0]); 
        for _ in range(3): p=np.polyfit(z,f,2,w=1/e); c=np.polyval(p,z)
        O.append((float(X[k]['obs_time_rv'])-1802.5,x,f/c,e/c,X[k]['radial_velocity'],X[k]['radial_velocity_error'],X[k]['rv_validity_flag'],k))
    return sorted(O,key=lambda o:o[0])
D=load(); LO,HI=np.log(8465.),np.log(8700.); n=int((HI-LO)/DK); KN=np.r_[[LO]*3,np.linspace(LO,HI,n+1),[HI]*3]; t=np.array([o[0] for o in D])
def cost(v,idx=None,extra=False):
    N=0;b=0;yy=0
    for i in (range(len(D)) if idx is None else idx):
        _,x,f,e=D[i][:4]; B=BSpline.design_matrix(np.clip(x-v[i]/C0,LO,HI-1e-12),KN,3).multiply((1/e)[:,None]).tocsr(); y=f/e; g=abs(f-1)<6*e+.7; B=B.multiply(g[:,None]).tocsr(); y=y*g; N=N+(B.T@B); b=b+B.T@y; yy+=y@y
    N=N.toarray(); N[np.diag_indices(len(N))]+=1e-3; c=cho_solve(cho_factor(N),b); return (yy-b@c,c) if extra else yy-b@c
def vel(p,P): return p[0]*np.sin(2*np.pi*t/P)+p[1]*np.cos(2*np.pi*t/P)
def best(P,idx=None,start=None):
    B=[]
    for a in ([start] if start is not None else [(75*np.cos(q),75*np.sin(q)) for q in np.arange(0,2*np.pi,np.pi/3)]):
        r=minimize(cost_p,a,args=(P,idx),method='Nelder-Mead',options=dict(xatol=.3,fatol=.3,initial_simplex=[a,(a[0]+15,a[1]),(a[0],a[1]+15)],maxiter=70)); B.append((r.fun,tuple(r.x)))
    return min(B)
def cost_p(p,P,idx): return cost(vel(p,P),idx)
def job(P): return (P,)+best(P)
if __name__=='__main__':
    print('visits',len(D),'S/N a pixel',np.round([np.median(o[2]/o[3]) for o in D],1)); [print('  %.3f'%o[0],o[4][:6],o[5][:5],o[6]) for o in D]
    with Pool(9) as p: R=p.map(job,[26.03,52.06,52.18,104.1,51.7,51.9,52.0,52.1,52.3,52.5,39.,65.])
    c0=cost(0*t); 
    for P,c,x in R: print('P %.2f gain over no motion %.1f K %.1f phase of fastest recession %.3f'%(P,c0-c,np.hypot(*x),np.arctan2(x[0],x[1])/2/np.pi%1))
