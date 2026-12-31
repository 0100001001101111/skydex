"""TESS light on the 9.856-day clock: strength and phase of the once-, twice-a-turn waves per sector; eclipse check."""
import numpy as np
from astropy.timeseries import LombScargle
p=np.load('fit_e.npz')['p']; T0=2457936.875-2457000; P,TI=p[8],p[9]+T0   # TI: star B recedes fastest
print('u=0 when B (brighter inner star) recedes fastest; conjunctions near 0.25 and 0.75'); FF=[]
for s in (1,28,68,95,103,105):
    t,f=np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T; f=(f-1)*1e6; u=2*np.pi*(t-TI)/P; x=(t-t.mean())/14; g=np.ones(len(t),bool)
    A=np.c_[np.ones(len(t)),x,x*x,np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)]
    for _ in range(5): b=np.linalg.lstsq(A[g],f[g],rcond=None)[0]; r=f-A@b; g=abs(r-np.median(r))<5*1.4826*np.median(abs(r-np.median(r)))
    fr=np.arange(.05,1,.002); pw=LombScargle(t[g],f[g]).power(fr); print('S%d'%s,'once a turn %5.0f ppm, twice %5.0f ppm; cos2u %5.0f sin2u %5.0f; left %4.0f ppm; strongest period %.2f d'%(np.hypot(b[3],b[4]),np.hypot(b[5],b[6]),b[5],b[6],np.std(r[g]),1/fr[pw.argmax()]))
    # eclipse check: dips of width .25 d at both conjunctions, against local light
    ph=((t-TI)/P)%1; m=np.array([np.median(f[abs(t-q)<.6]) for q in t]); h=f-m; FF.append((ph,h))
ph=np.concatenate([a for a,_ in FF]); h=np.concatenate([b for _,b in FF])
B=np.array([np.mean(h[(abs((ph-c+.5)%1-.5)<.0125)&(abs(h)<3000)]) for c in np.arange(0,1,.025)]); print('light in 40 phase bins after a 1.2-day running median: scatter %.0f ppm, lowest %.0f at %.3f; at 0.25 %.0f, at 0.75 %.0f'%(B.std(),B.min(),.025*B.argmin(),B[10],B[30]))
