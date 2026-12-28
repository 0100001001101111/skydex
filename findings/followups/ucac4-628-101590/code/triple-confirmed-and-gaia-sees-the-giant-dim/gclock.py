"""Delay size from Gaia photometry alone (own start time, TESS period, TESS dip shape), and dip depth per colour."""
import warnings;warnings.filterwarnings('ignore')
from gdip import *
print('-----')
sun=-dl*b[6]/b[7]      # seconds, giant's own light delay
def chi(q,off,f1=None,ret=False,col=1,per=0.):
    ph_=(((t-2433.4)*86400+q*sun-p[0]-off*60-per*((t-2433.4)/.98289))/p[1])%1;m=np.interp(ph_,X,M);yy=f[:,col];g=np.isfinite(yy);L=np.array([np.ones(len(t)),t-t.mean(),(t-t.mean())**2,-m/-M.min()]).T[g];yy=yy[g]/np.median(yy[g])*1e6;w=np.ones(g.sum())
    for _ in range(15):      # robust: Student-like weights
        c_=np.linalg.lstsq(L*w[:,None]**.5,yy*w**.5,rcond=None)[0];r=yy-L@c_;w=1/(1+(r/s_/2.5)**2)
    v=np.sum(2.5**2*np.log(1+(r/s_/2.5)**2))
    return (v,-c_[3],s_*np.linalg.inv((L*w[:,None]).T@L)[3,3]**.5,r) if ret else v
s_=s
Q=np.arange(-1.6,3.01,.1);F=np.arange(-30,30.1,1.);G=np.array([[chi(q,o) for o in F] for q in Q]);i,j=np.unravel_index(G.argmin(),G.shape);v=G.min(1)
ok=Q[v-v.min()<1];ok2=Q[v-v.min()<4];print('Gaia alone: size %.1f (1 sigma %.1f..%.1f, 2 sigma %.1f..%.1f), start %+.0f min against TESS; no delay costs %.1f; upside down (-0.74) costs %.1f; size 0.74 costs %.1f'%(Q[i],ok.min(),ok.max(),ok2.min(),ok2.max(),F[j],np.interp(0,Q,v)-v.min(),np.interp(-.74,Q,v)-v.min(),np.interp(.74,Q,v)-v.min()))
fo=np.array([chi(.727,o) for o in F]);print('at size 0.73 the Gaia eclipses are off by %+.0f min (1 sigma %.0f..%.0f)'%(F[fo.argmin()],F[fo<fo.min()+1].min(),F[fo<fo.min()+1].max()))
for n,c1 in(('G',1),('BP',2),('RP',3)):
    s_=1724 if c1==1 else 1.48*np.nanmedian(abs(f[:,c1]/np.nanmedian(f[:,c1])-1))*1e6;x_=chi(.727,0,ret=True,col=c1);print(n,'dip %.0f +- %.0f ppm, noise %.0f'%(x_[1],x_[2],s_))

# planted: dips of the TESS shape on Gaia's dates, added to the leftovers in random order (whole days kept together)
s_=1724;v,D0,_,r0=chi(.727,F[fo.argmin()],ret=True);rng=np.random.default_rng(4);out=[]
base=lambda q,o:(lambda ph:np.interp(ph,X,M)/-M.min()*D0)((((t-2433.4)*86400+q*sun-p[0]-o*60)/p[1])%1)
keep=f[:,1].copy();fr=[]
for n in range(200):
    k=rng.integers(5,len(t)-5);f[:,1]=1e6+base(.727,0.)+np.roll(r0,k)*rng.choice([-1,1]);G2=np.array([chi(.727,o) for o in np.arange(-24,24.1,2)]);oo=np.arange(-24,24.1,2)[G2.argmin()];fr.append(oo)
    if n<60:G3=np.array([min(chi(q,o) for o in np.arange(oo-6,oo+6.1,3)) for q in np.arange(-.6,2.6,.2)]);out.append(np.arange(-.6,2.6,.2)[G3.argmin()])
f[:,1]=keep;fr=np.array(fr);print('planted start 0: found mean %.1f scatter %.1f min; as early as the real one: %d of 200 | planted size 0.73: mean %.2f scatter %.2f'%(fr.mean(),fr.std(),(abs(fr)>=abs(F[fo.argmin()])).sum(),np.mean(out),np.std(out)))
for lab,k in(('first half',t<np.median(t)),('second half',t>=np.median(t))):
    T0,F0,S0_=t,f,sun;t,f,sun=t[k],f[k],sun[k];w=np.array([chi(.727,o) for o in F]);print(lab,'BTJD %.0f-%.0f offset %+.0f min (1 sigma %.0f..%.0f)'%(t.min(),t.max(),F[w.argmin()],F[w<w.min()+1].min(),F[w<w.min()+1].max()));t,f,sun=T0,F0,S0_
