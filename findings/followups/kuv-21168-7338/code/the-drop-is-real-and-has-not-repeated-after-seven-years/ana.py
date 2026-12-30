"""Change of the star from window to window in g and r, in circles of four sizes, against comparison stars in the same images; the same for every comparison star in turn.
Zero = MJD 60440-60700 (May 2024 to January 2025)."""
import pandas as pd,numpy as np
S=2274129833990167680; d=pd.read_csv('phot.csv'); d=d[d.sid.notna()].copy(); d['sid']=d.sid.astype('int64'); d['b']=d.f.str.extract(r'_(z[gri])_')[0]
E=[('before drop',58190,58312),('2018 drop',58313,58450),('Jul-Nov 2020',59060,59180),('Dec 2020-Jan 2021',59180,59250),('Feb-Jul 2021',59250,59400),('2025',60700,61000),('Nov 2025-Jan 2026',61000,61100)]; REF=(60440,60700); out=[]
mad=lambda v:1.4826*(v-v.median()).abs().median()
for b in('zg','zr'):
    for r in('1.5','2.5','4.0','6.0'):
        x=d[d.b==b]; P=-2.5*np.log10(x.assign(q=x['f'+r].clip(lower=1)).pivot_table(index='mjd',columns='sid',values='q')); C=x.groupby('sid')[['g','c','sep']].first(); P=P[P[S].notna()]
        P=P.loc[:,P.notna().mean()>.85]; ref=(P.index>REF[0])&(P.index<REF[1])
        def off(s,cs):
            cs=[c for c in cs if c!=s]; Z=P[cs]-P[cs][ref].median()
            sd=1.4826*Z.sub(Z.median(axis=1),axis=0).abs().median(); w=1/(sd**2+.003**2); z=(Z*w).sum(axis=1)/(Z.notna()*w).sum(axis=1)
            o=P[s]-P[s][ref].median()-z; return o-o[ref].median()
        cs=[c for c in P if c!=S]; A={s:off(s,cs) for s in [S]+cs}; o=A[S]
        for n,a,e in E:
            f=lambda q:q[(q.index>=a)&(q.index<e)].dropna()
            k=f(o)
            if len(k)<3: continue
            er=1.253*np.hypot(mad(k)/len(k)**.5,mad(o[ref])/ref.sum()**.5); oth=pd.Series({c:f(A[c]).median() for c in cs})
            out.append((b,r,n,len(k),k.median(),er,len(oth),mad(oth),oth.min(),oth.max()))
        # the step itself, and the Dec 2020 dip against the weeks around it
        for n,(a1,e1),B in(('STEP 2018',(58313,58450),[(58190,58312)]),('DIP Dec 2020',(59180,59250),[(59060,59180),(59250,59400)])):
            def st(q):
                k=q[(q.index>=a1)&(q.index<e1)].dropna(); l=pd.concat([q[(q.index>=a)&(q.index<e)] for a,e in B]).dropna(); return (k.median()-l.median(),1.253*np.hypot(mad(k)/max(1,len(k))**.5,mad(l)/max(1,len(l))**.5),len(k))
            v=st(o); oth=pd.Series({c:st(A[c])[0] for c in cs}); out.append((b,r,n,v[2],v[0],v[1],len(oth),mad(oth),oth.min(),oth.max()))
        if r=='2.5': o.rename('off').reset_index().to_csv(f'lc_{b}.csv',index=False)
R=pd.DataFrame(out,columns='band circle window images change err others spread lowest highest'.split()).round(4); R.to_csv('season.csv',index=False)
print(R[R.circle=='2.5'].to_string(index=False)); print(R.pivot_table(index=['band','window'],columns='circle',values='change',sort=False).to_string())
