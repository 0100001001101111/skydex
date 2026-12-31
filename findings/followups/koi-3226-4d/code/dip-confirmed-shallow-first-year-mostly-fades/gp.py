"""Own measurement of small Kepler dips. python3 gp.py kic flux(PDC|SAP). Not taken from the entry.
The star's variation is a Gaussian process (two Matern-3/2 terms + white noise), its five numbers fitted to each quarter by maximum
likelihood with the dips of all listed signals left out. For EVERY moment of the light (steps of half an hour) and three dip lengths we
store the two sums that give the depth of a dip centred there and its error (generalised least squares, all points of the quarter at once).
All later tests read only these sums. Output d/<kic>_<flux>.npz"""
import sys,glob,numpy as np
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from astropy.io import fits
KIC,FL=sys.argv[1],sys.argv[2]
SIG={'005544450':[(4.293888,133.51002,3.6),(6.93650854,133.98309,3.7)],'006198256':[(3.548287,131.83563,3.3)]}[KIC]
LEN=(2.6,3.5,4.6); U=(.30,.31)
def shape(x,T,b=.4,k=.009):
    v=2*np.sqrt((1+k)**2-b*b)/T; X=(x[...,None]+np.linspace(-.5,.5,9)*.4904)*v; z=np.sqrt(X*X+b*b)
    mu=np.sqrt(np.clip(1-np.minimum(z,1-1e-9)**2,0,1)); return ((1-U[0]*(1-mu)-U[1]*(1-mu)**2)*np.clip((1+k-z)/(2*k),0,1)).mean(-1)
def kern(dt,p):
    s1,r1,s2,r2,w=np.exp(p); a=np.sqrt(3)*dt
    return s1**2*(1+a/r1)*np.exp(-a/r1)+s2**2*(1+a/r2)*np.exp(-a/r2)
def run(f):
    h=fits.open(f); d=h[1].data; q=h[0].header['QUARTER']; t=np.array(d['TIME'],float); y=np.array(d['PDCSAP_FLUX' if FL=='PDC' else 'SAP_FLUX'],float)
    ok=np.isfinite(t)&np.isfinite(y)&(np.array(d['SAP_QUALITY'])&0b1101111111&~0==0); t,y=t[ok],y[ok]; y=(y/np.median(y)-1)*1e6
    x=2*(t-t[0])/np.ptp(t)-1; y=y-np.polyval(np.polyfit(x,y,3 if FL=='PDC' else 5),x)
    for _ in range(3):     # single wild points: against the mean of the four neighbours
        m=np.median([np.roll(y,r) for r in(-2,-1,1,2)],0); r=y-m; k=np.abs(r)<5*1.4826*np.median(np.abs(r)); t,y=t[k],y[k]
    out=np.ones(len(t),bool)
    for P,T0,D in SIG: out&=np.abs((t-T0+P/2)%P-P/2)>.6*D/24+.01
    a,b=t[out],y[out]; s=np.std(b); wn=1.4826*np.median(np.abs(np.diff(b)))/2**.5
    n=600; blocks=[slice(i,i+n) for i in np.linspace(0,max(0,len(a)-n),4).astype(int)]     # four pieces of about 12 days
    def nll(p):
        if not(np.log(.02)<p[3]<p[1]<np.log(30)) or p.min()<-2: return 1e12
        o=0
        for B in blocks:
            K=kern(np.abs(a[B][:,None]-a[B][None]),p)+4*s*s; K[np.diag_indices_from(K)]+=np.exp(2*p[4])
            try: c,_=cho_factor(K,lower=True,check_finite=False)
            except Exception: return 1e12
            o+=np.log(np.diag(c)).sum()+.5*b[B]@cho_solve((c,_),b[B],check_finite=False)
        return o
    p0=np.array([np.log(s),np.log(1.),np.log(max(wn,10)),np.log(.15),np.log(wn*.8)]); r=minimize(nll,p0,method='Nelder-Mead',options=dict(maxfev=200,xatol=.02,fatol=.05,initial_simplex=np.vstack([p0,p0+np.diag([.4,.4,.4,-.5,-.3])]))); p=r.x
    K=kern(np.abs(t[:,None]-t[None]),p)+100*s*s; K[np.diag_indices_from(K)]+=np.exp(2*p[4]); Ci=np.linalg.inv(K); z=Ci@y
    tc=np.arange(t[0],t[-1],.5/24); N=np.zeros((len(LEN),len(tc))); De=N.copy(); inside=np.zeros(len(tc)); 
    for i,c in enumerate(tc):
        j0,j1=np.searchsorted(t,[c-.13,c+.13]); 
        if j1-j0<3: continue
        u=(t[j0:j1]-c)*24; inside[i]=(np.abs(u)<1.6).sum(); S=np.stack([-shape(u,L) for L in LEN]); N[:,i]=S@z[j0:j1]; De[:,i]=np.einsum('ij,jk,ik->i',S,Ci[j0:j1,j0:j1],S)
    print(q,len(t),np.round(np.exp(p),2),'white from differences %.0f'%wn,'error of one 3.5 h dip %.0f ppm'%np.median(De[1][inside>=5]**-.5),r.nfev,flush=True)
    return q,tc,N,De,inside
if __name__=='__main__':
    fs=sorted(glob.glob('lc/kplr%s*'%KIC),key=lambda f:-len(fits.getdata(f))); R=sorted(Pool(9).imap_unordered(run,fs),key=lambda r:r[0])
    np.savez('d/%s_%s.npz'%(KIC,FL),q=np.concatenate([[r[0]]*len(r[1]) for r in R]),tc=np.concatenate([r[1] for r in R]),N=np.concatenate([r[2] for r in R],1),D=np.concatenate([r[3] for r in R],1),n=np.concatenate([r[4] for r in R]))
