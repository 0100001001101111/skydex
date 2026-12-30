"""1 minutes: the three pairs of 23 Nov 2017, star and every field star. 2 colour of the fade against field stars. 3 position and shape of the star when faint."""
import pandas as pd,numpy as np
S=5134239605407145216; A={a:pd.read_csv(f'all_{a}.csv') for a in('f0','f1','f2')}
print('1. second exposure over first, 23 Nov 2017 (6 minutes apart in g, 4 in r, 8 in i)')
N=[('g','c4d_171123_0522','c4d_171123_0528'),('r','c4d_171123_0520','c4d_171123_0524'),('i','c4d_171123_0518','c4d_171123_0526')]
fs=sorted(A['f1'][A['f1'].band.eq('i')].f.unique()); 
for a in A:
    o=A[a]; tot={}
    for b,_,_ in N:
        q=o[(o.band==b)&o.f.str.contains('_171123_')].sort_values('mjd'); f1,f2=q.f.unique()[:2]; x=q[q.f==f1].set_index('sid'); y=q[q.f==f2].set_index('sid'); c=x.index.intersection(y.index); x,y=x.loc[c],y.loc[c]; ok=(x.bad==0)&(y.bad==0)&(x.F>5*x.Fe); x,y=x[ok],y[ok]
        R=y.F/x.F; e=R*np.hypot(np.hypot(x.Fe/x.F,y.Fe/y.F),.007); 
        for s in R.index: tot.setdefault(s,[]).append((R[s]-1,e[s]))
        h=[s for s in R.index if s!=S and .3<x.F[s]/x.F[S]<6]; z=((R-1)/e)[h]; print('  ',a,b,f1[4:17],f2[4:17],'star ratio %.3f+-%.3f'%(R[S],e[S]),'| %d field stars of .3-6 times its flux: worst %.1f sigma, spread %.2f'%(len(h),abs(z).max(),z.std()),'ratios %.3f to %.3f'%(R[h].min(),R[h].max()))
    k={s:(sum(v/e**2 for v,e in t)/sum(1/e**2 for _,e in t)*sum(1/e**2 for _,e in t)**.5) for s,t in tot.items() if len(t)==3}; print('   ',a,'three colours together: star %.1f sigma; %d field stars, largest %.1f'%(k[S],len(k)-1,max(abs(v) for s,v in k.items() if s!=S)))
o=A['f1']; o=o[o.bad.eq(0)|o.sid.eq(S)]; y=2000+(o.mjd-51544.5)/365.25; n=o[y<2016.6].groupby(['sid','band']).F.mean().rename('n'); o=o.join(n,on=['sid','band']); o['sh']=o.F/o.n; o['se']=o.Fe/o.n; o['mm']=-2.5*np.log10(o.sh.clip(lower=.02)); o['me']=1.0857*o.se/o.sh
o['t']=o.f.str[4:10]; print('2. fade in magnitudes, and field stars with the same steps'); E=[('Oct 2016',['160929','160930','161001','161005','161028','161203']),('23 Nov 2017',['171123']),('Dec 2017-Feb 2018',['171224','180205']),('Sep-Oct 2018',['180916','180918','181001','181028']),('Nov-Dec 2018',['181126','181202'])]; C=[]
for nm,t in E:
    q=o[o.t.isin(t)]; out=[]
    for b in 'griz':
        w=q[(q.band==b)]; s=w[w.sid==S]
        if not len(s): continue
        m=np.average(s.sh,weights=1/s.se**2); e=max(sum(1/s.se**2)**-.5,s.sh.std()/len(s)**.5 if len(s)>1 else 0); h=w[(w.sid!=S)&w.G.between(19,21)].groupby('sid').mm.mean().dropna(); out.append((b,-2.5*np.log10(m),1.0857*e/m,1.48*(h-h.median()).abs().median(),len(h))); C.append((nm,)+out[-1])
    print('  %-18s'%nm,' '.join('%s %.2f+-%.2f (field %.3f, %d)'%u for u in out))
pd.DataFrame(C,columns='period band fade err field_scatter n_field'.split()).round(3).to_csv('colour.csv',index=False)
g=o[(o.band=='g')]; r=o[o.band=='r']; P=[]
for (ta,ga),(tb,gb) in [((x,y),(x,y)) for x,y in o[['t','f']].drop_duplicates().values if '_g_' in y for y in [y]]:
    c=r[r.t==ta]
    if not len(c): continue
    t0=g[g.f==ga].mjd.iloc[0]; fr=c.iloc[(c.mjd-t0).abs().argmin()].f; a=g[g.f==ga].set_index('sid'); b=c[c.f==fr].set_index('sid'); i=a.index.intersection(b.index); d=(a.mm[i]-b.mm[i]); e=np.hypot(a.me[i],b.me[i]); h=[s for s in i if s!=S and 19<a.G[s]<21 and np.isfinite(d[s])]; P.append((ga[4:17],fr[4:17],d[S],e[S],1.48*np.median(abs(d[h]-np.median(d[h]))),max(abs(d[h])),len(h)))
print('   reddening in g-r against normal, nearest exposures'); [print('   %s %s  %+.2f+-%.2f | field stars typical %.3f, largest %.3f of %d'%p) for p in P if p[0]>'16']
