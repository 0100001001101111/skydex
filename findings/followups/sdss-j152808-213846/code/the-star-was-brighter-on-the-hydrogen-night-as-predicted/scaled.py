import pandas as pd,numpy as np
d=pd.read_csv('flux.csv',dtype={'exposure':str}); d['plate']=d.file.str[:4]
for pl,me in(('3949','3949-55650-0316'),('2161','2161-53878-0003')):
    for col in('flux','raw'):
        for b in('g','r','rb'):
            q=d[(d.plate==pl)&(d.band==b)]; p=q.pivot_table(index='file',columns='exposure',values=col); p=p.loc[:,p.loc[me].notna()]; p=p[(p>0).all(axis=1)]; m=-2.5*np.log10(p); m=m.sub(m.mean(axis=1),axis=0)
            le=q.groupby('file').lambda_eff.first().reindex(m.index); o=m[m.index!=me]; same=o[le.reindex(o.index)==le[me]] if pl=='3949' else o
            z=m.loc[me]-same.median(); sc=1.48*(same-same.median()).abs().median()
            print(pl,col,b,len(same),'star',np.round(z.values,3),'scatter',np.round(sc.values,3))
