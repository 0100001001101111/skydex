"""Two stars, each with its own free spectrum (disentangling). Host A: star 1 carries the 9-day motion. Host B: star 2 does."""
from two import *
def fit2(v1,v2,lm=300.,use=None,DD=None,full=False):
    N=sp.block_diag([PEN*lm,PEN*lm]).tocsc()+sp.eye(2*NG)*2.; b=np.zeros(2*NG); yy=0
    for j,(tt,x,y,w,*_) in enumerate(DD or D):
        if use is not None and not use[j]: continue
        A=sp.hstack([interp(x-v1[j]),interp(x-v2[j])]).tocsr(); W=A.multiply(w[:,None]).tocsr(); N=N+W.T@A; b+=W.T@(y-1); yy+=(w*(y-1)**2).sum()
    T=splu(N.tocsc()).solve(b); c=yy-b@T; return (c,T) if full else c
def job(a): h,Ko,KB,K=a; return (base-fit2(Ko*OU-(K*SI if h=='A' else 0),-KB*OU-(K*SI if h=='B' else 0)))/SC
if __name__=='__main__':
    L=[('A',Ko,KB,K) for Ko in (7.5,12,16) for KB in (6,14,22) for K in (0,7,11,15,20)]+[('B',Ko,KB,K) for Ko in (7.5,12,16) for KB in (6,14,22) for K in (-60,-35,-15,15,25,35,45,55,70,85,100,120)]
    with PE(9) as ex: g_=np.array(list(ex.map(job,L,chunksize=4)))
    for h in 'AB':
        for K in sorted({l[3] for l in L if l[0]==h}): i=[k for k,l in enumerate(L) if l[0]==h and l[3]==K]; k=i[int(np.argmax(g_[i]))]; print('host %s, 9-day swing %4d: gain %.1f at outer %.1f / %.0f'%(h,K,g_[k],*L[k][1:3]))
