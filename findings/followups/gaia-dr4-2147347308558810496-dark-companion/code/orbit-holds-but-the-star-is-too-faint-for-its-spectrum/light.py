"""Mass of the visible star; largest wobble that ordinary stars can make; next close passage and speed change"""
from post import *
C=np.load('chain.npy'); F=Fit(data()); rng=np.random.default_rng(4); q=C[rng.integers(0,len(C),20000)]; P,a=np.exp(q[:,0]),q[:,3]; w=F.plx(q,rng)+.054
MK=14.558+rng.normal(0,.087,len(q))-5*np.log10(100/w)-.02; x=MK-7.5; c=[-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4]; M=10**sum(k*x**i for i,k in enumerate(c)); print('absolute K',pct(MK),'mass from K (Mann et al. 2019)',pct(M,3))
al=((a/w)**3/P**2)**(1/3); print('wobble scaled for distance and period',pct(al)); m=M; print('dark companion with this mass',pct(m2(al**3,m)))
# main sequence: mass, absolute G (Pecaut & Mamajek table, rounded)
ms=np.array([.08,.1,.123,.162,.184,.23,.27,.37,.44,.50,.57,.63,.68,.73,.78,.88,1.0]); mg=np.array([18.5,16.2,14.9,13.4,12.8,12.0,11.4,10.4,9.7,9.0,8.4,7.9,7.45,7.0,6.5,5.7,4.7])
L=lambda z:10**(-.4*(np.interp(z,ms,mg)-np.interp(.64,ms,mg)))
def A(m1,m2,l): T=m1+m2; b=l/(1+l); return abs(m2/T-b)*T**(1/3)
z=np.arange(.08,.641,.005); print('one ordinary companion: at most %.2f'%max(A(.64,m,L(m)) for m in z)); print('two ordinary companions (any two): at most %.2f'%max(A(.64,m+n,L(m)+L(n)) for m in z for n in z))
for r in (0,.2,.3,.4,.5):
    k=[wd for wd in np.arange(.3,3,.01) if A(.64,wd+r,L(r) if r else 0)>=np.median(al)]; lo=[wd for wd in np.arange(.3,3,.01) if A(.64,wd+r,L(r) if r else 0)>=np.percentile(al,2.5)]; print('dark mass needed beside a red dwarf of %.1f: %.2f (at least %.2f), its light in G %.1f%%'%(r,k[0],lo[0],100*(L(r) if r else 0)))
T=q[:,2]+2017.5
for n in (1,2): print('close passage',n,pct(T+n*P,2))
K=29.785*a/w*np.sqrt(1-q[:,4]**2)/P/np.sqrt(1-q[:,1]**2); print('speed half range km/s',pct(K,1))
def rv(y):
    x=((y-T)/P%1)*2*np.pi; E=x+q[:,1]*np.sin(x)
    for _ in range(30): E=E-(E-q[:,1]*np.sin(E)-x)/(1-q[:,1]*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+q[:,1])*np.sin(E/2),np.sqrt(1-q[:,1])*np.cos(E/2)); return K*(np.cos(nu+q[:,5])+q[:,1]*np.cos(q[:,5]))
r0=rv(2027.0)
for y in np.arange(2027.0,2028.6,.125): d=rv(y)-r0; print('%.3f'%y,'speed change since 1 January 2027 (size only, sign unknown)',pct(d,1))
s=rng.permutation(len(q)); print('orbits around: data cover %.2f of a period (%s)'%(np.median(5.0857/P),pct(5.0857/P)))
