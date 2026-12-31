"""1) TESS against ASAS-SN hour by hour for stars 2, 5 and 7; 2) HD 297152 by camera; 3) every star folded on the dates of the others"""
import pandas as pd,numpy as np
F=pd.read_csv('fit.csv').set_index('no');C=pd.read_csv('ent/rg_catalog.csv').set_index('no');T=pd.read_csv('ent/rg_tess.csv'); N={n:pd.read_csv('n_%d.csv'%n) for n in F.index}
fold=lambda t,T0,P:((t-T0)/P+.5)%1*P-P/2
for n in (2,5,7,6):
    r=F.loc[n]; g=N[n]; x=fold(g.t,r.mid,r.period); q=T[T.no==n]; y=fold(q.bjd,r.mid,r.period); w=r.length*.9+.4; step=w/7
    print('\n%d %s  days from ASAS-SN mid | ASAS-SN g, V (nights) | TESS (hours)'%(n,r['name']))
    for a in np.arange(-w,w,step):
        G=g[(x>=a)&(x<a+step)]; k=q[(y>=a)&(y<a+step)]; v=lambda b:(G[G.band==b].r.median(),(G.band==b).sum())
        print('%+6.2f | %+.3f (%d)  %+.3f (%d) | %s'%((a+step/2,)+v('g')+v('V')+(' '.join('S%d %+.3f'%(s,h.mag.median()) for s,h in k.groupby('sector')) or '-',)))
    print('TESS spans', [(int(s),round(h.min(),2),round(h.max(),2)) for s,h in y.groupby(q.sector)])
r=F.loc[6]; g=N[6]; x=abs(fold(g.t,C.tess_mid_bjd[6],C.period_d[6]))<.336; print('\nHD 297152 by camera'); 
for b in ('g','V'):
    for c,h in g[g.band==b].groupby(g.cam.str[:2]):
        k=x[h.index]
        if k.sum()>1: print(b,c,'in',int(k.sum()),'median %+.3f'%h.r[k].median(),'others %+.3f, 95%% below %.3f'%(h.r[~k].median(),h.r[~k].quantile(.95)))
q=g[x]; cy=np.round((q.t-C.tess_mid_bjd[6])/C.period_d[6]); print(' '.join('%d:%+.3f'%(a,b) for a,b in q.groupby(cy).r.median().items()))
# swap test
A=np.full((15,15),np.nan)
for i in F.index:
    g=N[i]
    for j in F.index:
        y=fold(g.t,C.tess_mid_bjd[j],C.period_d[j]); q=g[abs(y)<max(C.tess_length_d[j],.8)*.42]; c=q.groupby(np.round((q.t-C.tess_mid_bjd[j])/C.period_d[j])).r.median(); A[i-1,j-1]=c.median() if len(c)>2 else np.nan
d=np.diag(A); o=A[~np.eye(15,dtype=bool)]; print('\nown dates: smallest %.3f; 210 swapped folds: rms %.4f, highest %.3f'%(d.min(),np.nanstd(o),np.nanmax(o)))
