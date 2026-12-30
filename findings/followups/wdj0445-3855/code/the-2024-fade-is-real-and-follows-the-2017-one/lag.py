"""Is the second fade a copy of the first? ASAS-SN g in 60-day bins, corrected by the median of the hot stars, plus Gaia before ASAS-SN g. Lag scan with the same test on every control star."""
import pandas as pd,numpy as np
from asan import o,ids,S,H,C,hot
b0=2017.42; o['b']=np.floor((o.y-b0)*6).astype(int)
def binned(i,w=6):
    q=o[['camera','b',i]].dropna(); r=[]
    for b,k in q.groupby('b'):
        x=k[i].values
        if len(x)>=5: m=np.median(x); r.append((b0+(b+.5)/6,-2.5*np.log10(m),1.0857*1.253*1.4826*np.median(abs(x-m))/len(x)**.5/m,len(x)))
    return pd.DataFrame(r,columns=['y','off','err','n']).set_index('y')
B={i:binned(i) for i in ids}; HH=[h for h in H if len(B[h])>40]; med=pd.DataFrame({h:B[h].off for h in HH}).median(axis=1)
s=B[S].copy(); s['hot']=med; s['corr']=s.off-s.hot; print(len(HH),'hot stars'); print(s.round(3).to_string()); s.reset_index().round(4).to_csv('bins.csv',index=False)
g=pd.read_csv('src/gaia_dr4_epoch.csv'); print(list(g.columns)); 
def G():
    k=g[(g.g_ok==1)] if 'g_ok' in g else g; m=k[k.decimal_year.between(2015.0,2017.5)].g_mag.median(); k=k.assign(v=(k.time_tcb_d//1)); v=k.groupby('v').agg(y=('decimal_year','mean'),g=('g_mag','median')); v['off']=v.g-m; return v
if 'decimal_year' in g:
    v=G(); v['q']=np.floor((v.y-2014.5)*3); print(v.groupby('q').agg(y=('y','mean'),off=('off','median'),n=('off','size')).round(3).to_string()); v.round(4).to_csv('gaia_visits.csv',index=False)
