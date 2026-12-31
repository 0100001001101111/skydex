"""Calendar dates used in the report, the 2010-2013 Pan-STARRS levels, and the check of the 26 July 2013 images."""
import pandas as pd,numpy as np
from datetime import date,timedelta
d=lambda m:(date(1858,11,17)+timedelta(days=int(np.floor(m)))).isoformat()
for m in(55765,56474,56476,56480,56486,56499,59517,59522,59890,59895,59897,60123,60125,60135,60463,60469,60472,60967,59930,59937): print(m,d(m))
s=pd.read_csv('ep/1829649475346614400.bin'); s['mjd']=s.g_obs_time+55197; s['v']=(s.g_obs_time.diff()>1).cumsum()
print([d(x) for x in s.groupby('v').mjd.mean().values[:9]], d(s.mjd.max()))
p=pd.read_csv('ps1nb.csv'); S=133723027442690859; p=p[p.psfFlux>0]; p['m']=-2.5*np.log10(p.psfFlux/3631)
for f,n in((1,'g'),(3,'i')):
    x=p[p.filterID==f]; k=x[x.psfQfPerfect>.95].groupby('objID').m.agg(['median','size']); k=k[(k['size']>=4)&k['median'].between(15.5,19.3)]; k=k.drop(S,errors='ignore')
    for im,y in x[x.imageID.isin(x[x.objID==S].imageID)].groupby('imageID'):
        r=(y.m-y.objID.map(k['median']))[y.psfQfPerfect>.95].dropna(); o=r.median(); me=y[y.objID==S].iloc[0]
        t=y[(y.psfQfPerfect>.4)&y.objID.map(k['median']).between(me.m-.5,me.m+.5)]; rr=(t.m-t.objID.map(k['median']))-o
        print(n,d(me.obsTime),'corrected %.3f good-pixel share %.2f seeing %.2f | %d similar stars, spread %.3f, share off by >.15 fainter %d'%(me.m-o,me.psfQfPerfect,me.psfMajorFWHM,len(rr),1.4826*rr.abs().median(),(rr>.15).sum()))
