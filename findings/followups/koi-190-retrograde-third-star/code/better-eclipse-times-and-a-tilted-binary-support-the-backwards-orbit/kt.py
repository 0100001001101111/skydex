"""Own eclipse times of KOI-190 from Kepler 1-minute and 30-minute data.
Shape: symmetric smooth trapezoid (mid time, depth, half width, ingress), the same for all, integrated over the exposure."""
import numpy as np,glob,pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares
T0,P=139.304542,12.26487906
def load(k,col='PDCSAP_FLUX'):
    t=[];f=[];e=[]
    for n in sorted(glob.glob(f'kep/*_{k}.fits')):
        d=fits.open(n)[1].data; m=((d['SAP_QUALITY']&1130799)==0)&np.isfinite(d[col])&np.isfinite(d['TIME']); md=np.median(d[col][m]); t+=[d['TIME'][m]];f+=[d[col][m]/md];e+=[d[col+'_ERR'][m]/md]
    return [np.concatenate(x).astype(float) for x in(t,f,e)]
def shape(x,hw,ing,ld):   # x days from mid; hw half width at half depth; ing length of the slope; ld curved floor
    a=abs(x); s=np.clip((hw+ing/2-a)/ing,0,1); s=s*s*(3-2*s); return s*(1-ld*np.clip(a/hw,0,1)**2)
def model(t,tc,dep,hw,ing,ld,ex):
    if ex<.005: return dep*shape(t-tc,hw,ing,ld)
    o=(np.arange(15)-7)/15*ex; return dep*np.mean([shape(t+d-tc,hw,ing,ld) for d in o],axis=0)
WIN=.45
def local(t,f,e,tc,par,ex,deg=2,free=()):
    """time of one eclipse: polynomial baseline solved inside, returns tc, error, chi2/n, depth scale"""
    m=abs(t-tc)<WIN; T,F,E=t[m],f[m],e[m]; x=(T-tc)/WIN; V=np.vander(x,deg+1)
    def lin(p):
        M=np.column_stack([V*(1-model(T,tc+p[0],par[0]*p[1],par[1]*p[2],par[2],par[3],ex))[:,None]]); w=1/E; c,*_=np.linalg.lstsq(M*w[:,None],F*w,rcond=None); return (F-M@c)*w
    full=lambda q:lin((q[0],q[1] if 'd' in free else 1,(q[2] if 'w' in free else 1)))
    k=[0]+([1] if 'd' in free else [])+([2] if 'w' in free else []); b=np.array([0.,1,1])
    def res(z): q=b.copy(); q[k]=z; return full(q)
    best=None
    for s in(-.012,-.004,.004,.012):
        z=b[k].copy(); z[0]=s; r=least_squares(res,z,x_scale=[.002]+[.02]*(len(k)-1),diff_step=1e-4 if len(k)>1 else None)
        if best is None or r.cost<best.cost: best=r
    J=best.jac; C=np.linalg.inv(J.T@J); n=len(T)
    return best,C,n,T,F,lin
