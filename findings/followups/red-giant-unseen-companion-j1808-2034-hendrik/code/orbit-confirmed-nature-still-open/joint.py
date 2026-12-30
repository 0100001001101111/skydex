# speeds (from raw pixels) with the period and phase of the brightness wave; do both agree? also an eccentric orbit
import numpy as np,sys
import orbit as O
from waves import gaia,fit,S
from multiprocessing import Pool
from scipy.optimize import minimize
L=gaia('ep/EPOCH_PHOTOMETRY.'+S); tg,m,e=L['g']; s=.0058
def light(P):  # chi2 of the Gaia G curve with cos/sin 1,2 waves and time of the deeper or shallower minimum (from the double wave)
    w=2*np.pi*tg/P; X=np.c_[np.ones(len(tg)),np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w)]; p,r,*_=np.linalg.lstsq(X,m,rcond=None); q=np.minimum(((m-X@p)/s)**2,12).sum(); C=np.linalg.inv(X.T@X)*s*s
    ph=np.arctan2(p[4],p[3])/4/np.pi*P; return q,ph,p,C   # magnitudes: maximum of m = minimum light at time ph (mod P/2)
def spec(P): c,x=O.best(P); return P,c,x
if __name__=='__main__':
    Ps=np.arange(51.6,52.61,.08)
    with Pool(9) as p: R=p.map(spec,Ps)
    c0=O.cost(0*O.t); l=np.array([light(P)[0] for P in Ps]); c=np.array([r[1] for r in R]); 
    for P,a,b,r in zip(Ps,l,c,R):
        T=light(P)[1]; tr=np.arctan2(r[2][0],r[2][1])/2/np.pi*P  # fastest recession
        k=((tr-T)/P)%.5; print('P %.2f light chi2 %.1f spectra gain %.1f K %.1f; fastest recession falls %.3f of an orbit after a minimum (0.25 expected)'%(P,a,c0-b,np.hypot(*r[2]),k))
    i=(l-l.min()+(c-c.min())/1.3).argmin(); P=Ps[i]; print('common period near',P)
    q=[]
    for P in np.arange(51.8,52.4,.005): q.append((light(P)[0],P))
    a,P=min(q); g=[x for v,x in q if v<a+1]; _,T,p,C=light(P); print('light only: P %.3f (%.3f-%.3f)'%(P,min(g),max(g)))
    # difference of the two minima: cos1 term at the minima
    w=2*np.pi*(tg-T)/P; X=np.c_[np.ones(len(tg)),np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w),np.cos(3*w)]; p=np.linalg.lstsq(X,m,rcond=None)[0]; C=np.linalg.inv(X.T@X)*s*s; print('minimum at T=%.2f; cos1 %.4f sin1 %.4f cos2 %.4f sin2 %.4f cos3 %.4f errors %.4f (mag, + = fainter at T)'%(T,*p[1:],C[1,1]**.5))
    # spectra with the phase fixed by light: K, and the sign (which minimum has the giant in front)
    for sg in(1,-1):
        for h in(0,):
            f=lambda K:O.cost(K*np.sin(2*np.pi*(O.t-T)/P)*sg); Ks=np.arange(50,105,6.); y=np.array([f(K) for K in Ks]); j=int(np.clip(y.argmin(),2,len(Ks)-3)); z=np.polyfit(Ks[j-2:j+3],y[j-2:j+3],2); print('  phase from light, sign %+d: K %.1f+-%.1f gain %.1f'%(sg,-z[1]/2/z[0],1/np.sqrt(abs(z[0])),c0-y.min()))
