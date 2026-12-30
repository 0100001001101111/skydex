"""Saves the outliers of each sector and compares stars seen in Sector 110 and in a control sector; writes the plot tables"""
import pandas as pd,numpy as np
from scan import load
A={s:load(s) for s in(110,109,88)}
for s,d in A.items():
    d[(d.tmag<14)&(d.crowdsap>.9)&(d.ratio<.8)].to_csv('out_%d.csv'%s,index=False)
    h=d[d.tmag.between(7,14)&(d.crowdsap>.9)]; c=h[h.tic<1e10]; print('Sector %d, magnitude 7 to 14, header share above 0.9: %d stars, %d with brightness share below 0.8 of it; with a normal catalogue number: %d, %d'%(s,len(h),(h.ratio<.8).sum(),len(c),(c.ratio<.8).sum()))
m=pd.concat([A[110].merge(A[o],on='tic',suffixes=('','_other')).assign(other=o) for o in(109,88)]); m=m[m.tmag.between(7,14)]; print('stars seen in 110 and in 109 or 88: %d (%d pairs)'%(m.tic.nunique(),len(m)))
hc=m.crowdsap/m.crowdsap_other; x=m[(hc>1.5)|(hc<1/1.5)]; print('header share changed by more than a factor 1.5:'); print(x[['tic','tmag','crowdsap','share','crowdsap_other','share_other','other']].round(3).to_string(index=False))
d=A[110]; d=d[d.tmag.between(7,14)&(d.tic!=143994382)&(d.tic<1e10)]; q=d.sample(150,random_state=1); w=lambda f,r:open(f,'w').write('header,brightness\n'+''.join('%.3f,%.3f\n'%tuple(z) for z in r)); w('p_all.csv',q[['crowdsap','share']].values); w('p_line.csv',[(0,0),(1,1)])
