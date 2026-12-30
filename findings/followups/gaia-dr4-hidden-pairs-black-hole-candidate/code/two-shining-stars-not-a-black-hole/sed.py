# giant + hot pair behind the same dust: magnitudes from 0.29 to 4.6 micron and the main-eclipse depths in seven bands, fitted together
import json,glob,csv,numpy as np
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits
from scipy.interpolate import CubicSpline
T=np.array(sorted(int(f[3:-5]) for f in glob.glob('ck/[0-9]*.fits'))); W=np.unique(np.r_[np.arange(2000,11500,10),np.arange(11500,60000,50)]).astype(float)
def spec(t,g): h=fits.open(f'ck/{t}.fits')[1].data; return np.interp(W,h['WAVELENGTH'],h[g].astype(float))
def f99(l,R=3.1):  # Fitzpatrick 1999, A(l)/E(B-V)
    x=1e4/l; c2=-.824+4.717/R; c1=2.03-3.007*c2; k=lambda x:c1+c2*x+3.23*x*x/((x*x-4.596**2)**2+(x*.99)**2)+.41*np.where(x>5.9,.5392*(x-5.9)**2+.05644*(x-5.9)**3,0)
    an=1e4/np.array([26500,12200,6000,5470,4670,4110,2700,2600.]); xs=np.r_[0,an]; v=[0,.26469*R/3.1,.82925*R/3.1,-.422809+1.0027*R+2.13572e-4*R*R,-5.13540e-2+1.00216*R-7.35778e-5*R*R,.700127+1.00184*R-3.32598e-5*R*R,1.19456+1.01707*R-5.46959e-3*R*R+7.97809e-4*R**3-4.45636e-5*R**4,k(1e4/2700)+R,k(1e4/2600)+R]
    return np.where(x>1e4/2700,k(x)+R,CubicSpline(xs,v)(x))
B='UVW1 U g zg V zr BP G RP i T J H K W1 W2'.split(); FI={}
for b in B:
    d=np.array([l.split()[:2] for l in open(f'filt/{b}.txt') if l.strip() and l[0]!='#'],float); FI[b]=np.interp(W,d[:,0],d[:,1],left=0,right=0)
w_=np.gradient(W); vg=fits.open('ck/vega.fits')[1].data; VG=np.interp(W,vg['WAVELENGTH'],vg['FLUX']); AB=.1088/W**2; NRM={b:(W*FI[b]*(AB if b in('UVW1','g','zg','zr') else VG)*w_).sum() for b in B}
OBS={'UVW1':(20.207,.15),'U':(17.58,.12),'g':(15.493,.05),'BP':(14.739,.04),'G':(13.098,.04),'RP':(11.828,.04),'i':(12.07,.07),'J':(9.462,.04),'H':(8.419,.04),'K':(7.999,.04),'W1':(7.735,.05),'W2':(7.805,.05)}
def depths(): 
    s=json.load(open('second.json')); return {'zg':s['ZTF g'][:2],'zr':s['ZTF r'][:2],'V':s['ASAS-SN V'][:2],'BP':s['Gaia BP'][:2],'G':s['Gaia G'][:2],'RP':s['Gaia RP'][:2],'T':(.0450,.0012)}
Gs={t:spec(t,'g15') for t in T if t<=5000}; Hs={t:spec(t,'g35' if t<=26000 else 'g40') for t in T if t>=6000}; GT=np.array(sorted(Gs)); HT=np.array(sorted(Hs)); E=np.arange(.6,2.6,.05)
def tab(R): 
    A={e:10**(-.4*e*f99(W,R)) for e in E}; f=lambda S:np.array([[[(W*FI[b]*S[t]*A[e]*w_).sum()/NRM[b] for b in B] for e in E] for t in sorted(S)]); return f(Gs),f(Hs)
def inter(Tb,X,t,e): # linear in log flux
    L=np.log(Tb); i=np.clip(np.searchsorted(X,t)-1,0,len(X)-2); j=np.clip(np.searchsorted(E,e)-1,0,len(E)-2); u=(t-X[i])/(X[i+1]-X[i]); v=(e-E[j])/.05; return np.exp((1-u)*(1-v)*L[i,j]+u*(1-v)*L[i+1,j]+(1-u)*v*L[i,j+1]+u*v*L[i+1,j+1])
D=depths(); io=[B.index(b) for b in OBS]; mo=np.array([OBS[b][0] for b in OBS]); so=np.array([OBS[b][1] for b in OBS]); idp=[B.index(b) for b in D]; do=np.array([D[b][0] for b in D]); sd=np.array([max(D[b][1],.03*D[b][0]) for b in D])
def mod(p,TB):  # Tg, Th, E(B-V), log angular size giant, log hot, share of the hot light lost
    g=inter(TB[0],GT,p[0],p[2])*np.exp(2*p[3]); h=inter(TB[1],HT,p[1],p[2])*np.exp(2*p[4]); return -2.5*np.log10(g+h),h/(g+h)
def lnp(p,TB,use=None):
    if not(3500<p[0]<5000 and 6000<p[1]<30000 and .6<p[2]<2.5 and .02<p[5]<.6): return -1e99
    m,f=mod(p,TB); return -.5*((((m[io]-mo)/so)**2)[slice(None) if use is None else use].sum()+(((p[5]*f[idp]-do)/sd)**2).sum())
def chain(a):
    seed,R,drop=a; TB=tab(R); r=np.random.default_rng(seed); use=np.array([b not in drop for b in OBS]); n=40; best=None; from scipy.optimize import minimize
    for t in(8000,12000,18000,25000):
        for tg in(3900,4400):
            q=minimize(lambda p:min(-lnp(p*np.array([1000,1000,1,1,1,1]),TB,use),1e9),[tg/1000,t/1000,1.4,np.log(5e-10),np.log(5e-11),.25],method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,adaptive=True))
            if best is None or q.fun<best.fun: best=q
    x0=best.x*np.array([1000,1000,1,1,1,1]); x=x0+r.normal(size=(n,6))*[20,200,.01,.01,.02,.005]; L=np.array([lnp(p,TB,use) for p in x]); K=[]
    for s in range(1500):
        for h in(0,1):
            i=np.arange(h,n,2); o=x[r.integers(0,n//2,len(i))*2+1-h]; z=(1+r.random(len(i)))**2/2; y=o+z[:,None]*(x[i]-o); l=np.array([lnp(p,TB,use) for p in y]); k=np.log(r.random(len(i)))<5*np.log(z)+l-L[i]; x[i[k]]=y[k]; L[i[k]]=l[k]
        if s>500 and s%5==0: K.append(x.copy())
    return a,2*best.fun,x0,np.concatenate(K)
if __name__=='__main__':
    J=[(1,3.1,()),(2,2.8,()),(3,3.4,()),(4,3.1,('UVW1',)),(5,3.1,('UVW1','U')),(6,3.1,('W1','W2','i'))]
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(chain,J))
    dk=1/(.1789358+.0565016); pc=3.0857e16; Rs=6.957e8; out={}
    for a,c,x0,K in R:
        TB=tab(a[1]); q=lambda v:'%.4g (%.4g to %.4g)'%tuple(np.percentile(v,[50,2.5,97.5])); f=np.array([mod(p,TB)[1] for p in K[::20]]); rad=lambda l:np.exp(l)*dk*1e3*pc/Rs
        print('R',a[1],'without',a[2],'chi2 %.1f for %d values, 6 free'%(c,len(OBS)-len(a[2])+len(D)),'| giant T',q(K[:,0]),'R',q(rad(K[:,3])),'| hot T',q(K[:,1]),'R both',q(rad(K[:,4])),'| E(B-V)',q(K[:,2]),'| lost',q(K[:,5])); print('   hot share of the light',{b:q(f[:,B.index(b)]) for b in('UVW1','U','zg','G','zr','T','RP','K')}); m,ff=mod(x0,TB); print('   fit-observed mag',{b:round(float(m[B.index(b)]-OBS[b][0]),2) for b in OBS},'depth fit/seen',{b:(round(float(100*x0[5]*ff[B.index(b)]),1),round(100*D[b][0],1)) for b in D})
        if a[0]==1: np.savez('sed.npz',K=K,fG=np.array([mod(p,TB)[1][B.index('G')] for p in K[::5]]),fT=np.array([mod(p,TB)[1][B.index('T')] for p in K[::5]]),K5=K[::5])
