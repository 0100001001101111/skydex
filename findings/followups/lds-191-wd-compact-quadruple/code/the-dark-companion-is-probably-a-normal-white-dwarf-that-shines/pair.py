"""Which white dwarfs fit both the brightness of LDS 191 B in 11 bands and the size of its wobble? Hydrogen white dwarfs of the Montreal tables (Bedard et al. 2020)."""
import glob,re,sys,numpy as np
from scipy.interpolate import RegularGridInterpolator as RG
B=[37,38,39,42,43,44,45,46,47,13,15]; NM='G BP RP u v g r i z J K'.split(); COL=B+[48]
OBS=np.array([14.735,14.673,14.842,14.593,14.708,14.604,14.832,15.188,15.440,15.053,15.135]); ERR=np.hypot([.003,.004,.004,.014,.011,.010,.007,.007,.008,.010,.043],[.02,.02,.02,.05,.05,.03,.03,.03,.03,.03,.03])
T=np.r_[np.arange(3000,17001,250),np.arange(17500,20001,500),np.arange(20500,40001,500)].astype(float); ms=[];G=[]
for f in sorted(glob.glob('mod/Table_Mass_*')):
    m=float(f.split('_')[-1]); rows=[]
    for l in open(f).read().split('Pure-helium')[0].split('\n'):
        p=l.split()
        if len(p)==49:
            try: rows.append([float(x) for x in p])
            except ValueError: pass
    a=np.array(rows); a=a[np.argsort(a[:,0])]; g=np.array([np.interp(T,a[:,0],np.log10(np.maximum(a[:,c],1.)) if c==48 else a[:,c],left=np.nan,right=np.nan) for c in COL]).T; ms.append(m); G.append(g)
ms=np.array(ms); I=RG((ms,T),np.array(G),bounds_error=False,fill_value=np.nan); PLX,EP=14.914+.03,.035; AU,EA=.8804,.0040; FP=(1419.9/365.25)**(2/3)
def mags(m,t): x=I(np.c_[m,t]); return x[:,:-1],x[:,-1]
kA=np.array([.95,1.1,.63,1.6,1.4,1.17,.87,.66,.5,.28,.12])   # dust per A_V
def chi_light(M,dm,av): r=(OBS-M-np.reshape(dm,(-1,1))-np.reshape(av,(-1,1))*kA)/ERR; return (r**2).sum(1)
def show(x,w): o=np.argsort(x); c=np.cumsum(w[o])/w.sum(); return '%.3g (68%% %.3g-%.3g, 95%% %.3g-%.3g)'%tuple(x[o][np.searchsorted(c,q)] for q in (.5,.16,.84,.025,.975))
if __name__=='__main__':
    print('tables',len(ms),ms.min(),ms.max()); g=np.random.default_rng(1); dm=5*np.log10(100/PLX)
    m=g.uniform(.32,.56,600000); t=g.uniform(14000,20500,600000); M,a=mags(m,t); av=abs(g.normal(0,.03,len(m))); c=chi_light(M,dm,av); c[np.isnan(c)]=1e9; w=np.exp(-.5*(c-c.min())); print('one white dwarf: chi2 %.1f in %d bands; mass'%(c.min(),len(OBS)),show(m,w),'temperature',show(t,w)); i=c.argmin(); print('   misfit by band',dict(zip(NM,((OBS-M[i]-dm-av[i]*kA)/ERR).round(1))))
    c1=c.min(); mm,ww=m,w; k=g.choice(len(m),20000,p=w/w.sum()); m1=m[k]; f=AU**3/(1419.9/365.25)**2; m2=np.full(len(k),.3)
    for _ in range(80): m2=(f*(m1+m2)**2)**(1/3)
    print('   then the dark companion: ',show(m2,np.ones(len(k))))
