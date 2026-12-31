"""2015 event with the scan-direction effect removed; colours of the event."""
import pandas as pd,numpy as np
from scan import r
from gaia import s
q=(r.yr<2015.5); c=(r.al.abs()<.10); f=r[~q&r.pa.notna()]
a=f[f.al.abs()<.10].dm; b=f[f.al.abs()>.15].dm; k=a.median()-b.median()
print('quiet visits 2015.7-2020: scan across the line (offset<0.10): %d visits median %+.3f; others: %d median %+.3f; effect %.3f'%(len(a),a.median(),len(b),b.median(),k)); print('expected if the faint source is added in full: %.3f'%(-2.5*np.log10(1+10**(-.4*(22.09-18.525)))))
rng=np.random.default_rng(1); v=f.dm.values; n=len(a); d=np.array([np.median(p[:n])-np.median(p[n:]) for p in (rng.permutation(v) for _ in range(20000))]); print('shuffled labels as large: %d of 20000'%(d<=k).sum())
r['c']=r.dm-np.where(c,k,0); print(r[q][['yr','pa','al','dm','c']].round(3).to_string(index=False))
g=r[~q&r.pa.notna()].c; print('later visits after correction: median %.3f, spread %.3f, brightest %.3f, n %d'%(g.median(),g.std(),g.min(),len(g)))
r.assign(x=r.yr,y=-100*r.c)[['x','y']].round(3).to_csv('p_gaia.csv',index=False)
# colours: weighted mean flux in bright visits (2014.97-2015.18) and quiet visits; clip outliers
B=s[s.yr.between(2014.97,2015.18)]; Q=s[s.yr>2015.7]
for b in('g','bp','rp'):
    def w(x):
        x=x.dropna(subset=[b+'_flux']); y=x[b+'_flux'].values; m=np.median(y); sc=1.4826*np.median(abs(y-m)); y=y[abs(y-m)<4*sc]; return y.mean(),y.std(ddof=1)/len(y)**.5,len(y)
    A,E,n=w(B); C,D,m=w(Q); print(b,'bright/quiet %.3f +- %.3f = %.3f mag (%d and %d passes)'%(A/C,A/C*np.hypot(E/A,D/C),2.5*np.log10(A/C),n,m),'+- %.3f'%(1.0857*np.hypot(E/A,D/C)))
