"""The published model curve (not refitted) against its own times and against the times from raw light"""
import pandas as pd,numpy as np
V=pd.read_csv('variants.csv'); E=pd.read_csv('src/eclipse_times.csv',comment='#'); K=E[E.source=='Kepler'].copy(); K['epoch']=K.epoch.astype(int); K=K.set_index('epoch')
g=lambda c,k:V[(V.cad==c)&(V.flux==k)&(V.deg==2)&(V.win==.45)].set_index('epoch')
s,l=g('s','SAP'),g('l','SAP'); s=s[s.err<2.5]; l=l[l.err<2.5]
B=pd.concat([s.assign(src='s'),l[~l.index.isin(s.index)].assign(src='l')]).sort_index(); B.to_csv('best.csv'); print('own times',len(B),'(1-min',(B.src=='s').sum(),'), new epochs',sorted(set(B.index)-set(K.index)),'missing',sorted(set(K.index)-set(B.index)))
def st(o,e,m): 
    w=1/e**2; r=o-m; r=r-(w*r).sum()/w.sum(); return f'n {len(o)} rms {r.std():.2f} min, chi2 {(w*r*r).sum():.0f}'
for nm,T in(('raw 1-min',s),('raw 30-min',l),('raw combined',B),('cleaned 1-min',g('s','PDCSAP')),('cleaned 30-min',g('l','PDCSAP'))):
    i=T.index.intersection(K.index); print(f'{nm:15s} own: {st(T.oc[i],T.err[i],K.model_oc_min[i])}  | entry same epochs: {st(K.oc_min[i],K.tc_err_min[i],K.model_oc_min[i])}')
i=B.index.intersection(K.index); r1=(B.oc-K.model_oc_min)[i]; r2=(K.oc_min-K.model_oc_min)[i]; print('largest shifts own-entry'); d=(B.oc-K.oc_min)[i]; print(pd.DataFrame(dict(d=d,own=r1,ent=r2,src=B.src[i]))[abs(d)>2].round(2))
