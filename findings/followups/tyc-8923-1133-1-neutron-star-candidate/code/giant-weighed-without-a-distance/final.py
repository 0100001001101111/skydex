"""Mass of each giant (TESS oscillations + K brightness + distance), then the companion mass with both errors; and tests with less data."""
import sys
from jf import *
from radius import rk
from scipy.stats import norm
from scipy.optimize import brentq
NM={'bd48':(42.1,1.5),'t3236':(40.8,1.8),'t8923':(38.2,1.0),'t8694':(44.6,3.)}
G={r['source_id']:r for r in csv.DictReader(open('g4.csv'))};TC={r['source_id']:r for r in csv.DictReader(open('tic.csv'))}
def st(q):return [q,np.r_[q[0]+.2,q[1:]],np.r_[q[0]-.2,q[1:]]]
def prep(d,M1,k,q0=None):
    c,q=fit(d,M1,grid(k,np.random.default_rng(1)),nf=60) if q0 is None else (0,q0);q=noise(d,q,M1);return fit(d,M1,[q])
def cut(d,mt,mv):
    n=dict(d)
    for a in('t','y','s','psi','f'):n[a]=d[a][mt]
    for a in('tv','v','sv'):n[a]=d[a][mv]
    return n
def low(d,M1,c,q,n=9.):
    # lightest companion within chi2 cost n
    f=lambda M:fit(d,M1,st(q),M2=M)[0]-c-n
    lo=q[6]
    while f(lo)<0 and lo>.3:lo-=.05
    return brentq(f,lo,lo+.05,xtol=.004)
def run(k):
    i,Me,se,_=S[k];d=load(k);c,q=prep(d,Me,k);w=solve(q,d,Me)[2][4]+d['zp'];sw=.02;T=float(G[i]['teff'] or TC[i]['teff']);A=float(G[i]['ag'] or 0);K=float(TC[i]['K']);o=[]
    if k in NM:
        n,sn=NM[k];rng=np.random.default_rng(0);z=rng.normal(size=(4,20000));t=T+90*z[1];R=np.array(rk(K+.025*z[3],w+sw*z[2],t,A));R*=1+.02*rng.normal(size=20000);m=(n+sn*z[0])/3090*R**2*np.sqrt(t/5777);M,sM=np.median(m),m.std();o.append(f"{k} giant: numax {n}+-{sn}, T {T:.0f}, AG {A:.2f}, parallax {w:.3f}, R {np.median(R):.1f}+-{R.std():.1f}, mass {M:.2f}+-{sM:.2f} (entry {Me}+-{se})")
    else:M,sM=Me,se;o.append(f"{k} giant mass from the entry {M}+-{sM}")
    def tail(d,q0,M,sM):
        gm=np.linspace(max(.6,M-3.5*sM),M+3.5*sM,9);z=[];lw=[]
        for m in gm:
            c,q=fit(d,m,st(q0));x=fit(d,m,st(q),M2=1.38)[0]-c;z.append(np.sign(q[6]-1.38)*np.sqrt(max(x,0)))
        x=np.linspace(gm[0],gm[-1],400);p=norm.pdf(x,M,sM);p/=p.sum();zz=np.interp(x,gm,z);return np.sum(p*norm.sf(zz)),(np.interp(3,z,gm) if z[0]<3<z[-1] else np.nan)
    for lab,(m_,s_) in dict(ours=(M,sM),entry=(Me,se),doubled=(M,2*sM)).items():
        c,q=fit(d,m_,st(q));P,h=tail(d,q,m_,s_);o.append(f"   {lab:8s} giant {m_:.2f}+-{s_:.2f}: companion {q[6]:.2f}, lightest at fixed giant mass (chi2 +9) {low(d,m_,c,q):.2f}; chance below 1.38: {P:.1e} = {norm.isf(P):.1f} sigma; 3-sigma safe if the giant is above {h:.2f}")
    c,q=fit(d,M,st(q));nt,nv=len(d['t']),len(d['tv'])
    for f in(.1,.2):
        tb=np.sort(d['t'])[int((1-f)*nt)];ta=np.sort(d['t'])[int(f*nt)]
        for lab,mt,mv in((f'last {f:.0%} of passes off',d['t']<tb,np.ones(nv,bool)),(f'last {f:.0%} of time off for both',d['t']<tb,d['tv']<tb),(f'first {f:.0%} of passes off',d['t']>=ta,np.ones(nv,bool))):
            n=cut(d,mt,mv);cc,qq=fit(n,M,st(q)+grid(k,np.random.default_rng(2))[:15],nf=80);o.append(f"   {lab}: P {np.exp(qq[0]):.1f}, companion {qq[6]:.2f}, lightest (chi2 +9) {low(n,M,cc,qq):.2f}")
    bs=np.arange(.6,1.31,.02);z=[fit(d,M,[q],beta=b)[0] for b in bs];j=np.argmin(z);g=bs[np.array(z)<min(z)+9];o.append(f"   light centre moves {bs[j]:.2f} ({g[0]:.2f}-{g[-1]:.2f}, 3 sigma) times as far as the giant: companion gives at most {(1-g[0])*q[6]/(M+q[6])*100:.0f}% of the light");return '\n'.join(o)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p:
        for o in p.imap(run,sys.argv[1:] or list(S)):print(o,flush=True)
