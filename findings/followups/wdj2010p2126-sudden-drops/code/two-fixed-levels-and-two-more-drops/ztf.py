"""ZTF field 592: every exposure is corrected with the median offset of the neighbours (median 15.5-19.0) in the same exposure; nightly means."""
import pandas as pd,numpy as np,os
RA,DE=302.744250,21.433587
def load(b):
    d=pd.concat([pd.read_csv(f'znb_{b}_{i}.csv',usecols=['oid','mjd','mag','magerr','catflags','ra','dec','chi','field'])for i in(0,1)]).drop_duplicates(['oid','mjd'])
    d=d[(d.field==592)&(d.catflags<32768)]; d['t']=d.mjd.round(5); m=d.groupby('oid').agg(ra=('ra','median'),dec=('dec','median'),m=('mag','median'),n=('mag','size'),sd=('mag',lambda x:1.4826*np.median(abs(x-x.median()))))
    m['sep']=np.hypot((m.ra-RA)*np.cos(np.radians(DE)),m.dec-DE)*3600; me=m.sep.idxmin()
    c=m[(m.m.between(15.5,19.0))&(m.n>.7*m.n.max())&(m.index!=me)]; d['r']=d.mag-d.oid.map(m.m)
    x=d[d.oid.isin(c.index)]; off=x.groupby('t').r.agg(['median','size']); off=off[off['size']>=.5*len(c)]['median']
    d=d[d.t.isin(off.index)]; d['c']=d.mag-d.t.map(off); d['night']=np.floor(d.mjd)
    N=d.groupby(['oid','night']).agg(c=('c','median'),n=('c','size'),e=('magerr',lambda x:np.sqrt(np.sum(x**2))/len(x))).reset_index(); return N,m,me,c
if __name__=='__main__':
    for b in 'gr':
        if not all(os.path.exists(f'znb_{b}_{i}.csv')and os.path.getsize(f'znb_{b}_{i}.csv')>1e5 for i in(0,1)): continue
        N,m,me,c=load(b); print(b,'star',m.loc[me].round(3).to_dict(),'neighbours',len(c)); s=N[N.oid==me]; s.to_csv(f'star_{b}.csv',index=False); N.to_pickle(f'N_{b}.pkl'); m.to_pickle(f'm_{b}.pkl')
        print(s.night.max(),len(s)); 
        for a,e in((59040,59620),(59860,60070),(60100,60150),(60440,60480)):
            x=s[s.night.between(a,e)]; print(' '.join('%d:%.2f'%(n,v) for n,v in zip(x.night,x.c)))
