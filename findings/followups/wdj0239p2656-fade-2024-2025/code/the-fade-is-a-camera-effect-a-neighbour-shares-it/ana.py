import pandas as pd,numpy as np
d=pd.read_csv('phot.csv'); S=126967724421337600; d=d[d.sid.notna()]; d['sid']=d.sid.astype('int64'); p=pd.read_csv('place.csv')
E=[('before',60480,60614),('Nov-Dec',60614,60676),('Jan-Mar',60676,60750),('gap',60750,60870),('after',60870,61100)]
for b in d.band.unique():
  for fld in d.field.unique():
    x=d[(d.band==b)&(d.field==fld)]
    if x.f.nunique()<10: continue
    print('\n==',b,fld)
    for r in('1.5','2.5','4.0','6.0'):
        P=(-2.5*np.log10(x.assign(q=x['f'+r].clip(lower=1)).pivot_table(index='mjd',columns='sid',values='q'))); g=x.groupby('sid').g.first(); c=[s for s in P if s!=S and g[s]<18.3 and P[s].notna().mean()>.9]
        if S not in P: continue
        for _ in range(3): z=P[c].sub(P[c].median()).median(axis=1); q=P.sub(z,axis=0)
        q=q-q[((q.index>60480)&(q.index<60614))|(q.index>60870)].median(); o=[]
        for n,a,e in E:
            k=q[(q.index>a)&(q.index<e)]
            if len(k)>1 and k[S].notna().any(): oth=k[c].median(); o.append('%s %+.3f+-%.3f (n%d; others sd %.3f, max %.3f)'%(n,k[S].median(),1.25*k[S].std()/len(k)**.5,len(k),oth.std(),oth.abs().max()))
        print('circle',r,len(c),'stars |',' | '.join(o))
s=d[d.sid==S].copy(); s=s.merge(p[['mjd','x','y']].assign(k=(p.mjd*1000).round()),left_on=(s.mjd*1000).round(),right_on='k',how='left',suffixes=('','_p')) if 0 else s
print(s.groupby(pd.cut(s.mjd,[60480,60614,60660,60750,60870,61100]))[['dx','dy','bad','pk','b','noise']].median().round(2)); print('masked near the star',s.bad.value_counts().to_dict())
