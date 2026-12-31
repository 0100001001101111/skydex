"""How well are the 2014-2018 eclipse dates known, and what should Gaia have seen? 200 draws of the 9 model numbers."""
from gaia_ecl import *
d=pd.read_csv('gaia_off.csv'); g=np.random.default_rng(1); n=200; ix=d.index[(abs(d.d0)<.12)|(abs(d.d1)<.12)]; T0=times(V,t2=3000.); out=[]
for i in range(n):
    T=times(V+E*g.normal(size=9),t2=3000.); out.append([min((d.t[j]-x[np.argmin(abs(x-d.t[j]))] for x in T),key=abs) for j in ix])
out=np.array(out)
for m in (1.0,2.0): U=times(V,t2=3000.,m12=m); print("pair mass %.1f instead of 1.4: dates before 2018 move by up to %.4f d"%(m,max(abs(U[0]-t).min() for t in T0[0] if -500<t<1300)))
for a,j in enumerate(ix): print('BTJD %8.2f offset %+.3f d, spread %.3f d, inside +-0.04 d in %3.0f%% of draws; Gaia %+.4f +- %.4f mag'%(d.t[j],[d.d0[j],d.d1[j]][int(abs(d.d1[j])<abs(d.d0[j]))],np.std(out[:,a]),100*np.mean(abs(out[:,a])<.04),d.off[j],d.e[j]))
