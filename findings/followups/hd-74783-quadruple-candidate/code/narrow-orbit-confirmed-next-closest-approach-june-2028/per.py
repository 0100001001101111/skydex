import numpy as np
from astropy.timeseries import LombScargle
fr=np.arange(.05,2,.001)
for s in (8,34,61,88,99):
    t,f=np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T; g=np.ones(len(t),bool)
    for _ in range(3): c=np.polyfit((t-t.mean())[g],f[g],2); y=f-np.polyval(c,t-t.mean()); g=abs(y)<5*1.48*np.median(abs(y))
    t,y=t[g],y[g]; L=[]
    for _ in range(4): p=LombScargle(t,y).power(fr); i=p.argmax(); w=2*np.pi*fr[i]*t; A=np.c_[np.ones(len(t)),np.cos(w),np.sin(w)]; b=np.linalg.lstsq(A,y,rcond=None)[0]; L.append((round(1/fr[i],2),round(1e6*np.hypot(b[1],b[2])))); y=y-A@b
    print(s,L,'rest %.0f'%(1e6*y.std()))
