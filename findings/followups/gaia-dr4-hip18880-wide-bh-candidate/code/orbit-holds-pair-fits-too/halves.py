"""HIP 29970: vibration measured in two halves of the TESS data, and the mass of the giant"""
from seis import *
from radius import rk
O=sectors('238926625','qlp');Q=np.array([psd(t,s) for _,t,s in O]);n=len(Q)
for lab,i in(('odd',range(0,n,2)),('even',range(1,n,2)),('all',range(n))):
    p=Q[list(i)].mean(0);c,w,h,d,_=peak(p,len(i),x0=42.);print(lab,'sectors %d numax %.1f spacing %.2f'%(len(i),c,dnu(p,c,w)[0]))
rng=np.random.default_rng(1);N=100000;T=rng.normal(5063,100,N);nu0=rng.normal(42.,.4,N);R=rk(5.344,3.686,5063,.07)*(1+rng.normal(0,.03,N));M=nu0/3090*R**2*np.sqrt(T/5777)*(1+rng.normal(0,.05,N));print('mass from distance %.2f +- %.2f, radius %.2f'%(np.median(M),M.std(),np.median(R)))
D=rng.normal(4.40,.05,N);M=(nu0/3090)**3*(D/135.1)**-4*(T/5777)**1.5*(1+rng.normal(0,.05,N));print('mass from spacing, no distance %.2f +- %.2f'%(np.median(M),M.std()))
