"""Oscillation frequency (numax) and spacing (dnu) of a red giant from all TESS sectors of one pipeline. python seis.py TIC [pipeline]"""
import glob,sys,re,numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle
from scipy.ndimage import gaussian_filter1d,median_filter
from scipy.optimize import minimize
nu=np.arange(8,270,.1)
def sectors(tic,pipe):
    o=[]
    for f in sorted(glob.glob(f't/*{pipe}*{tic}*')):
        h=fits.open(f)[1].data;t=np.array(h['TIME'],float);n=h.columns.names
        y=np.array(h['PDCSAP_FLUX'] if 'PDCSAP_FLUX' in n else h['SAP_FLUX'],float);q=np.array(h['QUALITY']);g=np.isfinite(t)&np.isfinite(y)&(q==0);t,y=t[g],y[g]
        if len(t)<300:continue
        y=y/np.median(y);b=np.floor(t*48);u,k=np.unique(b,return_inverse=True);c=np.bincount(k);t=np.bincount(k,t)/c;y=np.bincount(k,y)/c   # 30 min bins
        s=np.zeros(len(t));br=np.r_[0,np.where(np.diff(t)>.4)[0]+1,len(t)];ok=np.ones(len(t),bool)
        for a,z in zip(br[:-1],br[1:]):
            if z-a<60:ok[a:z]=False;continue
            s[a:z]=y[a:z]/gaussian_filter1d(median_filter(y[a:z],49,mode='nearest'),12,mode='nearest')-1
        t,s=t[ok],s[ok];m=abs(s)<5*1.4826*np.median(abs(s));t,s=t[m],s[m]
        if len(t)<400:continue
        o.append((int(re.search(r's(\d{4})',f)[1]),t,s))
    return o
def psd(t,s):return LombScargle(t,s).power(nu*.0864,normalization='psd')*2/len(t)*1e12*(t[-1]-t[0])*.0864/2
def peak(p,n,lo=18,hi=120,x0=None):
    # white noise + two smooth slopes + bell, fitted by likelihood of averaged spectra
    sel=(nu>12)&(nu<265);f=nu[sel];P=p[sel];w=np.median(P[f>220])/np.log(2)**(1/n if n<3 else 0)
    def mod(q):
        W,A,B,H,c,s=np.exp(q);return W+A/(1+(f/B)**4)+H*np.exp(-.5*((f-c)/s)**2)
    best=None
    for c in ([25,33,42,55,75] if x0 is None else [x0]):
        r=minimize(lambda q:np.sum(np.log(mod(q))+P/mod(q)) if lo<np.exp(q[4])<hi and .06<np.exp(q[5]-q[4])<.35 else 1e12,np.log([w,3*P[(f<20)].mean(),20,P[abs(f-c)<5].mean(),c,.15*c]),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-3,fatol=1e-2))
        if best is None or r.fun<best.fun:best=r
    r0=min((minimize(lambda q:(lambda M:np.sum(np.log(M)+P/M))(np.exp(q[0])+np.exp(q[1])/(1+(f/np.exp(q[2]))**4)),np.log([w,P[f<20].mean(),b]),method='Nelder-Mead').fun for b in(15,30,50)))
    q=np.exp(best.x);return q[4],q[5],q[3]/(q[0]+q[1]/(1+(q[4]/q[2])**4)),(r0-best.fun)*n*(nu[1]-nu[0])*.0864*25,best.x
def dnu(p,c,wd):
    # autocorrelation of the flattened spectrum near numax
    m=abs(nu-c)<2.2*wd+5;x=p[m]/gaussian_filter1d(p,60)[m];x=gaussian_filter1d(x,1.5);x-=x.mean();a=np.correlate(x,x,'full')[len(x)-1:];a/=a[0];l=np.arange(len(a))*.1;e=.267*c**.764;g=(l>.75*e)&(l<1.3*e);j=np.argmax(np.where(g,a,-9));return l[j],a[j],e
if __name__=='__main__':
    tic,pipe=sys.argv[1],sys.argv[2];O=sectors(tic,pipe)
    if not O:sys.exit(f'{tic} {pipe} none')
    Q=np.array([psd(t,s) for _,t,s in O]);n=len(Q);p=Q.mean(0);c,w,h,d,_=peak(p,n);rng=np.random.default_rng(1);b=[]
    for _ in range(min(60,200) if n>2 else 0):
        try:b.append(peak(Q[rng.integers(0,n,n)].mean(0),n,x0=c)[0])
        except Exception:pass
    D=dnu(p,c,w);bd=[dnu(Q[rng.integers(0,n,n)].mean(0),c,w)[0] for _ in range(200)] if n>2 else [0]
    print(f"{tic} {pipe} sectors {n} {[k for k,_,_ in O]} numax {c:.1f} +- {np.std(b) if b else np.nan:.1f} width {w:.1f} height/background {h:.2f} likelihood gain {d:.0f} | dnu {D[0]:.2f} (acf {D[1]:.2f}, expected {D[2]:.2f}, 16-84% {np.percentile(bd,16):.2f}-{np.percentile(bd,84):.2f})",flush=True)
