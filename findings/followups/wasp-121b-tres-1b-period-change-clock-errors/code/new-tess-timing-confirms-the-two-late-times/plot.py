"""Plot tables: seconds after the straight line through my TESS times, against year"""
import csv,numpy as np
from pred import tess,line,DAY
E,T,s,S=tess('WASP-121'); r=line(E,T,s); at=r[0]; P=r[7]; yr=lambda t:round(2000+(t-2451544.5)/365.25,3)
def w(f,q): open(f,'w').write('year,seconds\n'+''.join('%s,%s\n'%x for x in q))
o=lambda t:round((t-at(round((t-at(0)[0])/P))[0])*DAY,1); q=[]
for k in np.unique(S):
    m=S==k; d=np.array([o(t) for t in T[m]]); v=1/s[m]**2; q.append((yr(T[m].mean()),round((d*v).sum()/v.sum(),1)))
w('p_tess.csv',q); w('p_space.csv',[(yr(t),o(t)) for t in (2457424.88673,2458191.11649,2458518.77202,2459867.642602,2460245.020395)]+[(yr(2456635.70832),o(2456635.70832))])
w('p_bad.csv',[(yr(2456635.70909),o(2456635.70909)),(yr(2460245.020345),round(o(2460245.020345)+89.7,1))])
k=13.9/(2/1e6/P*365.25*DAY*1e3); W=1/s**2; A=np.vander(E/1e3,2,increasing=True); L=np.linalg.solve((A*W[:,None]).T@A,(A*W[:,None]).T@(k*(E/1e3)**2)); w('p_drift.csv',[(yr(at(e)[0]),round((k*(e/1e3)**2-L[0]-L[1]*e/1e3)*DAY,1)) for e in range(-850,2900,125)])
