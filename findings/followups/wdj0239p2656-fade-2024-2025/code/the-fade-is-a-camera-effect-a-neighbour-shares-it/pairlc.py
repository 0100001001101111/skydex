"""The white dwarf (W) and two unrelated neighbours, A 50 arcsec and B 48 arcsec away, in ZTF's own light curves (field 605)"""
import pandas as pd,numpy as np
D={}
for n,f in(('W','ztf.csv'),('A','nA.csv'),('B','nB.csv')):
    d=pd.read_csv(f); d=d[(d.catflags==0)&(d.field==605)]; D[n]=d
    print(n,d.groupby(['filtercode','oid']).mag.agg(['size','median']).round(3).to_dict('index'))
for b in('zg','zr'):
    print('\n',b,'all changes against 1 July to 31 Oct 2024'); X={}
    for n in D: x=D[n][D[n].filtercode==b].set_index('mjd').mag; x=x[~x.index.duplicated()]; X[n]=x-x[(x.index>60492)&(x.index<60614)].median()
    for a,e in((58300,59000),(59000,59700),(59700,60492),(60492,60614),(60614,60630),(60630,60660),(60660,60700),(60700,60740),(60740,60870),(60870,61000)): print('  ',a,e,' '.join('%s %+.3f+-%.3f (%d)'%(n,x.median(),1.25*x.std()/len(x)**.5,len(x)) for n in X for x in [X[n][(X[n].index>a)&(X[n].index<e)]] if len(x)>2))
    j=pd.concat({n:X[n] for n in X},axis=1); j.index=j.index.round(3); j=j.groupby(level=0).first().dropna(); f=j[(j.index>60614)&(j.index<60750)]; q=j[(j.index<60614)&(j.index>59700)]; print('  same images: fade W %.3f A %.3f, W minus A %+.3f +- %.3f (%d); shot-to-shot match W-A in the fade %.2f, before %.2f'%(f.W.median(),f.A.median(),(f.W-f.A).median(),1.25*(f.W-f.A).std()/len(f)**.5,len(f),f.W.corr(f.A,method='spearman'),q.W.corr(q.A,method='spearman')))
    if b=='zg':
        print('  nights around the start:'); print(j[(j.index>60600)&(j.index<60625)].round(3).to_string())
        for n in('W','A'):
            x=X[n]; x=x[x.index>60480]; g=((x.index-60480)//10).astype(int); o=x.groupby(g).agg(['median','size']); o=o[o['size']>1]; pd.DataFrame({'day':(o.index*10+5+60480-60614),'change':(100*o['median']).round(2)}).to_csv(f'p_{n}.csv',index=False)
