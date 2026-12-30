"""Was there a fade seven years before the first one (drop expected 2010.7 to 2011.9)? Pan-STARRS single images 2010-2014 against comparison stars; then Gaia 2014-2020."""
import pandas as pd,numpy as np
S=5106303390063163008; d=pd.read_csv('ps1.csv'); d=d[(d.psfFlux>0)&(d.psfQfPerfect>.95)&(d.psfQf>.85)]; d['m']=-2.5*np.log10(d.psfFlux); d['yr']=2000+(d.obsTime-51544.5)/365.25; out=[]
for f,b in enumerate('grizy',1):
    x=d[d.filterID==f]; P=x.pivot_table(index='obsTime',columns='sid',values='m'); 
    if S not in P: continue
    P=P[P[S].notna()]; cs=[c for c in P if c!=S and P[c].notna().mean()>.6]; P=P-P.median()
    def off(s): Z=P[[c for c in cs if c!=s]]; o=P[s]-Z.median(axis=1); return o[Z.notna().sum(axis=1)>=4]
    o=off(S); oth={c:off(c) for c in cs}; sc=np.median([1.48*(v-v.median()).abs().median() for v in oth.values()])
    n=o.groupby(o.index.astype(int)).agg(['median','size']); print('\n',b,'images',len(o),'comparison stars',len(cs),'their scatter %.3f'%sc); 
    for t,r in n.iterrows(): c=[v[(v.index>t)&(v.index<t+1)].median() for v in oth.values()]; print('   %.2f  star %+.3f (%d images)  others: spread %.3f'%(2000+(t-51544.5)/365.25,r['median'],r['size'],np.nanstd(c))); out.append((b,2000+(t-51544.5)/365.25,r['median'],r['size'],np.nanstd(c)))
pd.DataFrame(out,columns='band year off n spread'.split()).to_csv('ps1_nights.csv',index=False)
g=pd.read_csv('src/gaia_dr4_epoch.csv'); g=g[g.g_ok==1]; print('\nGaia, against 2016.5-2018.2'); r=g[g.decimal_year.between(2016.5,2018.2)].g_mag.median()
for a,b in((2014.6,2015.3),(2015.3,2016),(2016,2016.5),(2016.5,2017.3),(2017.3,2018.2),(2018.5,2019.05),(2019.2,2020.1)):
    x=g[g.decimal_year.between(a,b)]; v=x.groupby((x.decimal_year*365.25//2)).g_mag.median(); print('  %.1f-%.1f %+.4f +- %.4f (%d visits)'%(a,b,v.median()-r,1.25*v.std()/len(v)**.5,len(v)))
