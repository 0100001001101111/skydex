"""Companion mass at the two distances, and how much extra parallax-like motion would be needed."""
from post import *
C=np.load('chain.npy'); F=Fit(data()); rng=np.random.default_rng(4); q=C[rng.integers(0,len(C),20000)]; P,a=np.exp(q[:,0]),q[:,3]; w=F.plx(q,rng)
for n,p,m in(('orbit parallax, star 0.55',w+.054,.55),('orbit parallax, star 0.64',w+.054,.64),('parallax 0.94 +- 0.07, star 0.70',rng.normal(.94,.07,len(q)),.70)): f=(a/p)**3/P**2; z=m2(f,np.full(len(q),m)); print(n,'companion',pct(z),'share above 1.38: %.2f'%(z>1.38).mean(),'above 2.3: %.2f'%(z>2.3).mean(),'speed half range',pct(29.785*a/p*np.sqrt(1-q[:,4]**2)/P/np.sqrt(1-q[:,1]**2),1))
