import pandas as pd,numpy as np
d=pd.read_csv('ztf.csv'); d=d[d.catflags==0]
for (f,b),x in d.groupby(['field','filtercode']):
    m=x[(x.mjd>59200)&(x.mjd<60650)].mag.median(); print('\n',f,b,x.ccdid.iloc[0],x.qid.iloc[0],len(x),'level %.3f'%m)
    for a in range(58200,61000,120):
        k=x[(x.mjd>=a)&(x.mjd<a+120)]
        if len(k)>2: print('  ',a,len(k),'%+.3f'%(k.mag.median()-m),'+-%.3f'%(1.25*k.mag.std()/len(k)**.5),'chi %.2f sharp %+.3f'%(k.chi.median(),k.sharp.median()))
s=pd.read_csv('sci.csv'); s['m']=s.obsjd-2400000.5; print(s.groupby(['field','filtercode','ccdid','qid']).m.agg(['size','min','max'])); print('after 60908:',s[s.m>60908].groupby(['field','filtercode']).size().to_dict(), 'latest',s.m.max())
n=pd.read_csv('near.csv').sort_values('sep'); print(n[n.g<17.8].head(14)[['source_id','ra','dec','g','bp_rp','sep']].to_string())
