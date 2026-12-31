"""Shape of the dip: which star density does it ask for? Grid over size ratio, crossing height and density, 30-minute exposures."""
import numpy as np
from blocked import blocked
from k2 import *
P,T0=2.4276,3385.2055; f0=lc(AP['main']); r,sd=clean(f0,intr(P,T0)); y=r/np.median(f0); s=sd/np.median(f0); ph=((t-T0+P/2)%P)-P/2; g=np.isfinite(r)&(abs(r)<6*sd)&(abs(ph)<.12); x,y=ph[g],y[g]
off=np.linspace(-.5,.5,9)*.0204
def lcv(k,b,rho,T): # rho in Suns
    a=4.2083*(rho*P**2)**(1/3); ci=b/a; q=2*np.pi*(x[:,None]-T+off)/P; d=a*np.sqrt(np.sin(q)**2+(ci*np.cos(q))**2); return -blocked(d.ravel(),1.,k,.3,.3).reshape(d.shape).mean(1)
if __name__=='__main__':
    RH=np.exp(np.arange(np.log(.5),np.log(40),.12)); Bs=np.arange(0,1.0,.1); Ks=np.arange(.05,.12,.004); Ts=(-.004,-.002,0,.002,.004); from multiprocessing import Pool
    L=[]
    for rh in RH:
        for b in Bs:
            for T in Ts:
                m0=lcv(.075,b,rh,T); A=(m0*m0).sum(); a_=(m0*y).sum()/A; c=((y-a_*m0)**2).sum()/s**2   # depth scaled freely
                L.append((rh,b,T,.075*np.sqrt(max(a_,0)),c))
    L=np.array(L); red=L[:,4].min()/(len(y)-4); w=np.exp(-(L[:,4]-L[:,4].min())/2/max(1,red)); pr=np.array([w[L[:,0]==a].sum() for a in RH]); pr/=pr.sum(); C=np.cumsum(pr); print('points',len(y),'chi2 per point %.2f'%red,'density 5/16/50/84/95%%:',[round(np.interp(q,C,RH),1) for q in (.05,.16,.5,.84,.95)],'best size ratio %.4f at density %.1f height %.1f'%(L[L[:,4].argmin()][3],*L[L[:,4].argmin()][:2]),'size ratio mean %.4f'%((w*L[:,3]).sum()/w.sum()))
    for nm,rh in (('one star (8.1)',8.1),('two equal stars (13.9)',13.9),('Sun-like (1)',1.)): i=abs(np.log(L[:,0]/rh))<.07; print(nm,'chi2 above best %.1f'%((L[i,4].min()-L[:,4].min())/max(1,red)),'size ratio %.4f'%L[i][L[i,4].argmin()][3])
