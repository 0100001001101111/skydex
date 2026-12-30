"""Extra checks with the published period: depth by sector-half prediction, mid-dip time per year, centre of the lost light, other periods (half, double), and the profile."""
import numpy as np,json
from dip import *
from dip import share
# 1. time of the dip early and late: scan shift
def scan(secs):
    x=np.arange(-30,31,1.)/1440; v=np.array([fit(a,secs=secs) for a in x]); chi=(v[:,0]/v[:,1])**2*np.sign(v[:,0]); k=chi.argmax(); ok=x[chi>chi.max()-1]*1440; return x[k]*1440,ok.min(),ok.max(),chi.max()**.5
for n,s in dict(early=[2,29],mid=[69],late=[96,106,107]).items(): print(n,'offset min %.0f (%.0f..%.0f) strength %.1f'%scan(s))
# 2. period fitted from the first four sectors only, blind to the later ones, and the reverse
def per(secs):
    best=[]
    for p in P+np.arange(-60,61,1.5)*1e-6:
        for a in np.arange(-20,21,2)/1440:
            A=B=0
            for s in secs:
                z=Z[s]; h=np.abs((z['t']-T0-a+p/2)%p-p/2)*24; c=float(z['cad']); g=np.clip(np.minimum(h+c/2,.2)-np.maximum(h-c/2,-.2),0,None)/c; u=g>0; n=N[s][int(z['iy']),int(z['ix'])]; A-=(g[u]*np.clip(z['S'][u,int(z['iy']),int(z['ix'])]/n,-5,5)).sum(); B+=(g[u]**2).sum()
            best.append((A/B**.5,p,a*1440))
    return max(best)
print('all: strength %.1f P %.6f offset %.0f min'%per(SEC))
# 3. centre of the lost light from the map
m,e=fit(0,full=True); z=m[7:16,7:16]; 
yy,xx=np.mgrid[-4:5,-4:5]; best=[]
for a in np.arange(-1,1.01,.05):
    for b in np.arange(-1,1.01,.05):
        p=np.exp(-((xx-a)**2+(yy-b)**2)/4/.75**2); c=(p*z).sum()/(p*p).sum(); best.append((((z-c*p)**2).sum(),a,b))
b0=min(best); print('centre of lost light, pixels from the dwarf: x %.2f y %.2f'%b0[1:])
# 4. profile in 8-minute steps
for lo in np.arange(-64,64,8.):
    a=b=0
    for s in SEC[1:]:
        q=Z[s]; h=((q['t']-T0+P/2)%P-P/2)*1440; u=(h>=lo)&(h<lo+8); n=N[s][int(q['iy']),int(q['ix'])]/RESP[s]; y=q['S'][u,int(q['iy']),int(q['ix'])]/RESP[s]; a+=(np.clip(y,-5*n,5*n)/n**2).sum(); b+=u.sum()/n**2
    print('%4d..%3d min  %.2f +- %.2f %%'%(lo,lo+8,100*a/b/FL,100*b**-.5/FL))
