"""TIC 352804248: how much does the dip depend on the way the light is made? Aperture and sky level changed, trend = straight line around each dip."""
import glob,re,numpy as np
from light import cut,ph,shape,binned
P,T0=10.0573,3541.9377; y,x=np.mgrid[:11,:11]-5
def depth(t,z,sh=0):
    a,b=binned(t,z); h=ph(a,P,T0+sh)*24; n=np.round((a-T0-sh)/P); o={}
    for m in np.unique(n):
        k=(n==m)&(np.abs(h)<16); i=k&(np.abs(h)<2.2)
        if i.sum()<7 or (k&(h<-4)).sum()<10 or (k&(h>4)).sum()<10: continue
        S=shape(h[k],.057,.4,6.3); g=np.ones(k.sum()); A=np.c_[np.ones(k.sum()),h[k]/10,-S/.057**2]
        for _ in range(8): p=np.linalg.lstsq(A*g[:,None],b[k]*g,rcond=None)[0]; r=b[k]-A@p; s=1.4826*np.median(np.abs(r)); g=1/np.sqrt(1+(r/2.5/s)**2)
        o[int(m)]=100*p[2]/p[0]
    return o
for sky in ('faint 30%','edge ring'):
    for R in (1.1,1.5,2.1,2.6,3.2):
        D={}; Z=[]
        for f in sorted(glob.glob('d/tc_352804248_*/*.fits')):
            t,F=cut(f); M=np.median(F,0); q=(M<np.percentile(M,30)) if sky[0]=='f' else (x*x+y*y>18)&(M<np.percentile(M,60)); f=(F-np.median(F[:,q],1)[:,None,None])[:,x*x+y*y<=R*R].sum(1); f/=np.median(f); D.update(depth(t,f))
            for sh in np.arange(1,9.1,.4): Z+=list(depth(t,f,sh).values())
        v=np.array(list(D.values())); s=1.4826*np.median(np.abs(np.array(Z)-np.median(Z))); print(sky,R,{k:round(a,2) for k,a in D.items()},'mean %.3f +- %.3f (scatter of %d places without a dip %.2f, their mean %.3f)'%(v.mean(),s/len(v)**.5,len(Z),s,np.median(Z)))
