"""lcfit.py <n>: fit the two-star model to Gaia (G, BP, RP) and TESS (QLP, raw) of one star; MCMC. Masses from Gaia's speed K1 with the fitted mass ratio and tilt.
Mode 'dark': companion gives no light."""
import sys,glob,numpy as np,emcee
from fold import N,SH,load,tconj
from model import curve
from astropy.io import fits
from scipy.optimize import minimize
T={'164926263130116736':'58287289','5920216043594219904':'75845708','5199054342693839872':'394826728','5833310404020514432':'424268327','6721476350561446784':'88608442'}
i=list(SH)[int(sys.argv[1])];mode=sys.argv[2] if len(sys.argv)>2 else 'free';NS=int(sys.argv[3]) if len(sys.argv)>3 else 700
o=N[i];P0,T0=o['period'],tconj(o);K,eK=o['semi_amplitude_primary'],1.
import csv
eK=[float(r['semi_amplitude_primary_error']) for r in csv.DictReader(open('nss.csv')) if r['source_id']==i][0]
t,B=load(i);GA=[(t[np.isfinite(B[b][0])],B[b][0][np.isfinite(B[b][0])]) for b in('bp','g','rp')]
TS=[]
if '--gaia' not in sys.argv:
    for f in sorted(glob.glob(f't/*qlp*{T[i]}*fits')):
        d=fits.open(f)[1].data;m=(d['QUALITY']==0)&(d['SAP_FLUX']>0);x,y=d['TIME'][m],d['SAP_FLUX'][m]/np.median(d['SAP_FLUX'][m])
        w=max(P0/250,.08);b=np.floor(x/w);u=[(x[b==k].mean(),np.median(y[b==k])) for k in np.unique(b) if (b==k).sum()>3];TS.append(np.array(u).T)
ph0=np.unique(np.r_[np.linspace(0,.09,28),np.linspace(.09,.41,12),np.linspace(.41,.5,28)]);pg=np.r_[ph0,1-ph0[-2::-1]]
LO=np.array([np.log(.15),np.radians(45),.4,.01,-6,-6,-6,-.03,-.004]);HI=np.array([np.log(8),np.pi/2,.999,.6,3,3,3,.03,.004])
SG,ST=.018,.008
ALT={"gd":dict(y=(.35,.27,.22)),"ld":dict(u1=(.65,.5,.42),u2=(.8,.65,.55))}.get(sys.argv[4] if len(sys.argv)>4 else "",{})   # other gravity or limb darkening
def model(p):
    q,inc,fill,r2=np.exp(p[0]),p[1],p[2],p[3];sb=np.exp(p[4:7])*(mode!='dark');F,l,rv=curve(ph0,q,inc,fill,r2,sb,**ALT);return np.c_[F,F[:,-2::-1]],l,rv
def chi(p,full=False):
    if np.any(p<LO)|np.any(p>HI):return (1e12 if not full else None)
    F,l,rv=model(p);P=P0*(1+p[8]);t0=T0+p[7]*P0+ (0)
    c=0;R=[]
    for j,(x,y) in enumerate(GA):
        # phases counted from mid-Gaia so that shift and period are independent
        ph=((x-REF)/P+PHR+(-p[7]))%1;m=-2.5*np.log10(np.interp(ph,pg,F[j]));r=y-m;r-=np.median(r);z=(r/SG)**2;c+=np.sum(9*np.log1p(z/9));R.append((ph,y,m+np.median(y-m)))
    for x,y in TS:
        ph=((x-REF)/P+PHR+(-p[7]))%1;m=np.interp(ph,pg,F[2]);A=np.c_[np.ones(len(x)),m,x-x.mean()]*1.;w=np.ones(len(x))
        for _ in range(3):
            C=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];w=1/np.sqrt(1+((y-A@C)/ST/3)**2)
        z=((y-A@C)/ST)**2;c+=np.sum(9*np.log1p(z/9))/4+ (0 if C[1]>0 else 1e4);R.append((ph,y,A@C))     # /4: neighbouring TESS points share their errors
    if full:return c,R,l,rv,F
    return c
REF=2600.;PHR=((REF-T0)/P0)%1
def main():
    rng=np.random.default_rng(1);best=[]
    for s in range(14):
        x0=np.r_[rng.uniform(-.5,1.2),np.radians(rng.uniform(72,89)),rng.uniform(.7,.98),rng.uniform(.03,.2),rng.uniform(-.5,1.5,3),rng.uniform(-.008,.008),rng.uniform(-3e-4,3e-4)]
        S=np.array([np.zeros(9)]+list(np.diag([.3,.06,.08,.04,.4,.4,.4,.006,2e-4])))+x0;S=np.clip(S,LO+1e-6,HI-1e-6)
        r=minimize(chi,x0,method='Nelder-Mead',options=dict(maxiter=320,initial_simplex=S,adaptive=True));best.append((r.fun,tuple(r.x)))
    best.sort();two=[]
    for z in best[:3]:r=minimize(chi,np.array(z[1]),method='Nelder-Mead',options=dict(maxiter=600,adaptive=True));two.append((r.fun,tuple(r.x)))
    two.sort();r=minimize(chi,np.array(two[0][1]),method='Nelder-Mead',options=dict(maxiter=600,adaptive=True));x=r.x;best=[(r.fun,)]+two[1:]+best[3:]
    c=r.fun;npt=sum(len(a[0]) for a in GA);print(i,mode,'best chi2 %.1f'%c,'(others',[round(b[0]) for b in best[1:5]],') points Gaia',npt,'TESS',sum(len(a[0]) for a in TS))
    (len(sys.argv)>4) or np.save(f"best_{i[:4]}_{mode}.npy",x);_,R,l,rv,F=chi(x,True);print('  q %.2f inc %.1f fill %.3f r2/a %.3f sb %s light share %s rv/a %.3f dphase %.4f dP/P %.5f'%(np.exp(x[0]),np.degrees(x[1]),x[2],x[3],np.exp(x[4:7]).round(2),l.round(3),rv,x[7],x[8]))
    if NS<10:return
    s2=max(1,c/(npt+sum(len(a[0]) for a in TS)/4));lp=lambda p:-chi(p)/2/s2
    nw=22;p0=x+rng.normal(size=(nw,9))*np.array([.03,.005,.005,.002,.03,.03,.03,.0003,1e-5]);p0=np.clip(p0,LO+1e-5,HI-1e-5)
    S=emcee.EnsembleSampler(nw,9,lp);S.run_mcmc(p0,NS);C=S.get_chain(discard=NS//2,thin=5,flat=True);np.save(f'chain_{i[:4]}_{mode}.npy',C)
    q=np.exp(C[:,0]);si=np.sin(C[:,1]);k1=rng.normal(K,eK,len(C));a=(k1*(1+1/q))*P0/50.5788/si*1.;M=a**3/(P0/365.25)**2/215.032**3;M1=M/(1+q);M2=M*q/(1+q)
    L=[];RV=[]
    for p in C[rng.integers(0,len(C),150)]:
        F,l,rv=model(p);L.append(l);RV.append(rv)
    f=lambda x:'%.3g +- %.2g'%(np.median(x),np.std(x));L=np.array(L)
    print('  scale chi2/%.2f; q %s; inc %s; fill %s'%(s2,f(q),f(np.degrees(C[:,1])),f(C[:,2])));print('  M1 %s, M2 %s, a %s, R1 %s, R2 %s Rsun; K2 %s'%(f(M1),f(M2),f(a),f(a*np.median(RV)),f(a*C[:,3]),f(k1/q)));print('  companion light share BP %s G %s RP %s; surface brightness ratio BP %s G %s RP %s'%(*[f(L[:,j]) for j in range(3)],*[f(np.exp(C[:,4+j])) for j in range(3)]))
if __name__=='__main__':main()
