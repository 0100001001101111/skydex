"""Low-altitude effect in the entry's red values: learn it from the long faint state 2018-2020 (airmass from the raw IRSA table), then remove it."""
import pandas as pd,numpy as np
z=pd.read_csv('entry_ztf_nights.csv'); z=z[z.field==592]; w=pd.read_csv('ztf.csv'); w['k']=w.mjd.round(4); w['band']=w.filtercode.str[1]
w=w[w.field==592].copy(); w['mjd']=w.hjd-2400000.5
o=[]
for b in 'gr': o.append(pd.merge_asof(z[z.band==b].sort_values('mjd'),w[w.band==b].sort_values('mjd')[['mjd','airmass','mag']],on='mjd',direction='nearest',tolerance=.0007))
z=pd.concat(o,ignore_index=True)
print('matched',z.airmass.notna().mean().round(3),'raw = entry value to',(z.mag-z.catalogue_mag).abs().quantile([.5,.99]).round(4).tolist())
P={}
for b in 'gr':
    q=z[(z.band==b)&(z.mjd<58905)&z.airmass.notna()]; X=np.clip(q.airmass-1.3,0,None); 
    m=q.corrected_mag.values; ok=np.ones(len(q),bool)
    for _ in range(5): A=np.c_[np.ones(ok.sum()),X[ok]]; c=np.linalg.lstsq(A,m[ok],rcond=None)[0]; r=m-c[0]-c[1]*X; ok=abs(r)<4*1.4826*np.median(abs(r))
    P[b]=c; print(b,'faint level %.3f, extra per unit airmass above 1.3: %.3f, images above 1.5: %d'%(c[0],c[1],(q.airmass>1.5).sum()))
z['c']=z.corrected_mag-z.band.map(lambda b:P[b][1])*np.clip(z.airmass-1.3,0,None)
z['n']=np.floor(z.mjd)
for a,e in((59170,59300),(59510,59680),(59885,60035),(60225,60410),(60650,60760)):
    print('---',a,e)
    for (n),x in z[z.n.between(a,e)].groupby(np.floor(z.n/5)*5): print(int(n),*['%s %.3f (%d, am %.2f)'%(b,y.c.median(),len(y),y.airmass.median()) for b,y in x.groupby('band')])
z.to_csv('mine.csv',index=False)
