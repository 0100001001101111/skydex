"""Eclipse test: smooth tidal curve (3 harmonics) against the same curve plus a dip at each conjunction; light lost at each dip."""
from fold import *
from scipy.optimize import least_squares
def dip(ph,c,w,g):
    x=np.abs((ph-c+.5)%1-.5);return np.clip((w-x)/(g*w),0,1)       # flat-bottom trapezoid, half-width w, ingress share g
def design(ph,n=3):return np.c_[[np.ones(len(ph))]+[f(2*np.pi*j*ph) for j in range(1,n+1) for f in(np.cos,np.sin)]].T
def fit(ph,y,s):
    A=design(ph);p=np.linalg.lstsq(A/s[:,None],y/s,rcond=None)[0];c0=np.sum(((y-A@p)/s)**2);best=(1e18,)
    # tidal curve + dips; tidal terms limited to cos1, cos2, cos3 (symmetric) and sin1
    B=np.c_[np.ones(len(ph)),np.cos(2*np.pi*ph),np.cos(4*np.pi*ph),np.cos(6*np.pi*ph),np.sin(2*np.pi*ph)]
    for w in np.arange(.03,.14,.01):
        for g in(.3,.6,1.):
            X=np.c_[B,dip(ph,0,w,g),dip(ph,.5,w,g)];q=np.linalg.lstsq(X/s[:,None],y/s,rcond=None)[0];c=np.sum(((y-X@q)/s)**2)
            if c<best[0]:best=(c,w,g,q,X)
    return c0,best
if __name__=='__main__':
    for i in SH:
        o=N[i];t,B=load(i);ph=((t-tconj(o))/o['period'])%1;print(i,'P %.2f'%o['period'])
        for b in('g','bp','rp'):
            y,e=B[b];k=np.isfinite(y)&np.isfinite(e);y,p_=y[k],ph[k];s0=.012;s=np.full(k.sum(),s0);c0,z=fit(p_,y,s)
            rng=np.random.default_rng(0);D=[]
            for _ in range(200):
                j=rng.integers(0,k.sum(),k.sum());q=np.linalg.lstsq(z[4][j],y[j],rcond=None)[0];D.append(q[-2:])
            sd=np.std(D,0);d0,d5=z[3][-2:];print(f"  {b}: scatter tidal only {np.sqrt(c0/k.sum())*s0:.3f}, with dips {np.sqrt(z[0]/k.sum())*s0:.3f} (half-width {z[1]:.2f}); dip phase 0 {d0:+.3f}+-{sd[0]:.3f}, phase 0.5 {d5:+.3f}+-{sd[1]:.3f}; tidal cos2 {z[3][2]:+.3f}; light lost when companion hidden {100*(1-10**(-.4*d0)):.0f}%")
