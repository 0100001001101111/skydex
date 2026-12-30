"""Change of the star from season to season in g, r, i and in circles of four sizes, against comparison stars in the same images; the same for every comparison star in turn"""
import pandas as pd,numpy as np
S=5106303390063163008; d=pd.read_csv('phot.csv'); d=d[d.sid.notna()].copy(); d['sid']=d.sid.astype('int64'); d['b']=d.f.str.extract(r'_(z[gri])_')[0]
E=[('2023-24',60180,60400),('2024-25',60480,60740),('Aug-Oct 25',60880,60969),('Oct 25-Feb 26',60969,61110),('Jul-Oct 26',61200,61400)]; rng=np.random.default_rng(1); out=[]
for b in('zg','zr','zi'):
    for r in('1.5','2.5','4.0','6.0'):
        x=d[d.b==b]; P=-2.5*np.log10(x.assign(q=x['f'+r].clip(lower=1)).pivot_table(index='mjd',columns='sid',values='q')); C=x.groupby('sid')[['g','c','sep']].first(); P=P[P[S].notna()]
        P=P.loc[:,P.notna().mean()>.85]; ref=(P.index>60480)&(P.index<60740)
        def off(s,cs):  # star s against comparison stars cs, weighted by their scatter
            cs=[c for c in cs if c!=s]; Z=P[cs]-P[cs][ref].median()
            for _ in range(2): sd=1.48*Z.sub(Z.median(axis=1),axis=0).abs().median(); w=1/(sd**2+.003**2); w=w/w.sum(); Z=Z.where(Z.notna()); z=(Z*w).sum(axis=1)/(Z.notna()*w).sum(axis=1)
            o=P[s]-P[s][ref].median()-z; return o-o[ref].median()
        cs=[c for c in P if c!=S and C.g[c]<17.2]; o=off(S,cs); T=[]
        for n,a,e in E:
            k=o[(o.index>a)&(o.index<e)]
            if len(k)<3 or n=='2024-25': continue
            nig=k.groupby(k.index.astype(int)).median(); nr=o[ref].dropna(); nr=nr.groupby(nr.index.astype(int)).median(); mad=lambda v:1.48*(v-v.median()).abs().median(); er=1.25*np.hypot(mad(nig)/len(nig)**.5,mad(nr)/len(nr)**.5); oth=pd.Series({c:off(c,cs)[(o.index>a)&(o.index<e)].median() for c in P if c!=S and C.g[c]<17.6})
            T.append('%s %+.3f+-%.3f (%d nights; %d others, spread %.3f, faintest %+.3f)'%(n,k.median(),er,len(nig),len(oth),1.48*(oth-oth.median()).abs().median(),oth.max())); out.append((b,r,n,k.median(),er,len(nig),len(oth),1.48*(oth-oth.median()).abs().median(),oth.max()))
        print(b,'circle',r,'comparison',len(cs),'|',' | '.join(T))
        if r=='4.0':
            w=o; w.groupby((w.index//30).astype(int)*30+15).agg(['median','size']).query('size>=2').round(4).to_csv(f'month_{b}.csv')
        if r=='2.5': o.rename('off').reset_index().to_csv(f'lc_{b}.csv',index=False); o_=P
pd.DataFrame(out,columns='band circle season change err nights others spread faintest'.split()).to_csv('season.csv',index=False)

# all circles agree? and the size of the drop per band, 2.5 and 4 pixels
for a in ('2.5','4.0'):
    for b in ('zg','zr'): q=[o for o in out if o[0]==b and o[1]==a]; print(b,a,' '.join('%s: %.1f sigma, %.0f times the spread of the others'%(o[2],o[3]/o[4],o[3]/max(o[7],.001)) for o in q if '23' not in o[2]))
