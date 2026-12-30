"""Parallax measured separately along RA and Dec with the orbit free. A true parallax gives the same value twice; a hidden one-year orbit would not."""
import numpy as np,post
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
d=post.data(); T=Time(d['t']+2017.5,format='jyear'); R=get_body_barycentric('earth',T).xyz.to_value('au')*1.01
a,b=np.radians([280.2521,54.5935]); pa=R[0]*np.sin(a)-R[1]*np.cos(a); pd=(R[0]*np.cos(a)+R[1]*np.sin(a))*np.sin(b)-R[2]*np.cos(b)
s,c=np.sin(d['psi']),np.cos(d['psi']); print('check of my factors against Gaia: scatter %.4f, slope %.4f'%((s*pa+c*pd-d['f']).std(),np.polyfit(d['f'],s*pa+c*pd,1)[0]))
C=np.load('chain.npy'); rng=np.random.default_rng(3); q=C[rng.integers(0,len(C),20000)]
w=1/(d['s']**2+.054**2); r=d['y'][None]-post.orb(d,q)
X=np.c_[s,c,s*pa,c*pd,s*d['t'],c*d['t']]; I=np.linalg.inv(X.T@(X*w[:,None])); L=np.linalg.cholesky(I); p=r@(X*w[:,None])@I+rng.normal(size=(len(q),6))@L.T
print('RA parallax',post.pct(p[:,2],3)); print('Dec parallax',post.pct(p[:,3],3)); print('difference',post.pct(p[:,2]-p[:,3],3))
# annual sine terms on both axes on top of the parallax
an=[s*np.cos(2*np.pi*d['t']),s*np.sin(2*np.pi*d['t']),c*np.cos(2*np.pi*d['t']),c*np.sin(2*np.pi*d['t'])]
X=np.c_[s,c,s*d['t'],c*d['t'],np.array(an).T]; I=np.linalg.inv(X.T@(X*w[:,None])); p=r@(X*w[:,None])@I
g=(np.arange(0,1,.01)); 
for n,i in(('RA',4),('Dec',6)): print(n,'yearly wobble size mas',post.pct(np.hypot(p[:,i],p[:,i+1]),3))
