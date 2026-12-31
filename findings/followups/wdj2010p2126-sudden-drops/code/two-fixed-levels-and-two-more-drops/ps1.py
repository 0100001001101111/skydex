"""Pan-STARRS: every image of the star corrected with the neighbours in the same image (offset from their own median), good detections only."""
import pandas as pd,numpy as np
d=pd.read_csv('ps1nb.csv'); d=d[(d.psfQfPerfect>.95)&(d.psfFlux>0)]; d['m']=-2.5*np.log10(d.psfFlux/3631); d['e']=1.0857*d.psfFluxErr/d.psfFlux; d['yr']=2016+(d.obsTime-57388.5)/365.25
S=133723027442690859; F='grizy'
for f in (1,2,3,4):
    x=d[d.filterID==f]; m=x.groupby('objID').m.agg(['median','size']); k=m[(m['size']>=5)&m['median'].between(15.5,19.3)].index.difference([S]); x=x.assign(r=x.m-x.objID.map(m['median']))
    n=x[x.objID.isin(k)].groupby('imageID').r.agg(['median','size',lambda v:1.4826*np.median(abs(v-v.median()))]); n.columns=['o','n','s']
    s=x[x.objID==S].set_index('imageID').join(n); s['c']=s.m-s.o; print(F[f-1]); print(s.sort_values('yr')[['yr','m','e','c','n','s','psfMajorFWHM']].round(3).to_string(index=False))
    # step 2010/11 -> 2013 of star and neighbours
    y=x.join(n,on='imageID'); y['c']=y.m-y.o; y=y[(y.n>=20)&(y.s<.06)]; A=y[y.yr<2012].groupby('objID').c.agg(['median','size']); B=y[y.yr>2012].groupby('objID').c.agg(['median','size'])
    j=A.join(B,lsuffix='a',rsuffix='b').dropna(); D=(j.medianb-j.mediana); 
    if S in D.index: q=D[D.index.isin(k)]; print('step 2010-11 to 2013: %.3f; neighbours median %.3f spread %.3f; as large %d of %d'%(D[S],q.median(),1.4826*(q-q.median()).abs().median(),(abs(q-q.median())>=abs(D[S]-q.median())).sum(),len(q)))
