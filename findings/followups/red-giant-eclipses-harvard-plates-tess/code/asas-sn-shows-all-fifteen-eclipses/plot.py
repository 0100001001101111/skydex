"""Plot tables: folded ASAS-SN g nights (medians in bins) of the four stars the plates left open; time in eclipse lengths"""
import pandas as pd,numpy as np
F=pd.read_csv('fit.csv').set_index('no')
for n in (6,7,10,15):
    r=F.loc[n]; g=pd.read_csv('n_%d.csv'%n); g=g[g.band=='g']; x=(((g.t-r.mid)/r.period+.5)%1-.5)*r.period/r.length; b=np.arange(-2,2.01,.2); o=[]
    for a in b[:-1]:
        k=(x>=a)&(x<a+.2)
        if k.sum()>2: o.append((round(a+.1,2),round(g.r[k].median(),4)))
    pd.DataFrame(o,columns=['x','y']).to_csv('p_%d.csv'%n,index=False)
