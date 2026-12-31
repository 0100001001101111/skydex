"""Outer orbit: which way does the bright star move (speeds), and which way do the eclipses move (timing)?"""
import numpy as np,pandas as pd
from speeds import *
ok=r.rv_validity_flag.astype(str)=='True'; t,v,s=r.t[ok].values,r.radial_velocity[ok].values,r.raw_radial_velocity_error[ok].values
KA=29.7847*.73995/.781412/(Po/365.25)/np.sqrt(1-e*e)*np.sin(np.radians(95.387)); print('outer speed of the bright star expected from its path on the sky: %.2f km/s; light time %.2f min'%(KA,.73995/.781412*499.005/60*np.sin(np.radians(95.387))))
def L(Ko,K9):
    b=None
    for g in (-25,-10):
        f=lambda p:nll([p[0],Ko if Ko is not None else p[3],(K9 if K9 is not None else p[2]),p[1],0],t,v,s,P,False); o=minimize(f,[g,1.8,12,Ko or 5],method='Nelder-Mead',options=dict(maxiter=3000,xatol=.01,fatol=.001)); b=o if b is None or o.fun<b.fun else b
    return 2*b.fun,b.x
for nm,Ko,K9 in (('as published, no 9-day',KA,0),('flipped, no 9-day',-KA,0),('as published, 9-day',KA,None),('flipped, 9-day',-KA,None),('no outer, 9-day',0,None),('outer free, 9-day',None,None)): q=L(Ko,K9); print('%-26s -2lnL %.1f, K9 %.1f'%(nm,q[0],0 if K9==0 else q[1][2]),'Ko %.1f'%q[1][3] if Ko is None else '')
x=[(k,L(None,k)[0]) for k in np.arange(0,28,2.)]; print('profile K9:',[(int(a),round(b,1)) for a,b in x])
O=pd.read_csv('ent/toi5013_timing_oc.csv'); T=O.t_mid_bjd.values-2457000; S=O.sigma_t_days.values; n=O.epoch.values
M=2*np.pi*(T-Tp)/Po; E=M.copy()
for _ in range(30): E=M+e*np.sin(E)
f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); z=(1-e*np.cos(E))*np.sin(f+w)*.73995/.781412*np.sin(np.radians(95.387))*499.005/86400   # delay of the bright star, published direction (RV>0 = receding)
def lin(cols): A=np.c_[tuple(cols)]/S[:,None]; p,_,_,_=np.linalg.lstsq(A,T/S,rcond=None); C=np.linalg.inv(A.T@A); return ((T/S-A@p)**2).sum(),p,np.sqrt(np.diag(C))
one=np.ones(len(T)); h2=[np.sin(2*(f+w)),np.cos(2*(f+w))]; q=n**2
for nm,c,k in (('straight line',[one,n],None),('line + bright star published',[one,n,z],2),('line + curve',[one,n,q],None),('line + curve + light time',[one,n,q,z],3),('line + P/2 waves',[one,n]+h2,None),('line + P/2 waves + light time',[one,n]+h2+[z],4),('line + curve + P/2 waves + light time',[one,n,q]+h2+[z],5)):
    a,p,er=lin(c); print('timing: %-40s chi2 %.1f, %d numbers'%(nm,a,len(c)),'| size in units of the bright star\'s light time %.2f +- %.2f'%(p[k],er[k]) if k else '')
print('timing, bright star fixed at +1: %.1f ; at -1: %.1f'%tuple((lambda y:min(((y-np.polyval(np.polyfit(n,y,1,w=1/S),n))/S)**2) and (((y-np.polyval(np.polyfit(n,y,1,w=1/S),n))/S)**2).sum())(T-k*z) for k in (1,-1)))
