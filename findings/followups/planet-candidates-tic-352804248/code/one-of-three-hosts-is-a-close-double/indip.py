"""Does the position move in the dips of TIC 423270845? If the hidden star were the one that dims, the light centre would jump towards the bright one."""
import numpy as np
from ap import load,base,fit
from fov import fovs,forms
s='2665201037380345472'; D=load(s); F=fovs(s,D); X=np.c_[base(D),forms(D,F)]
b=2455197.5+(D[:,0]+7.5)*365.25-2457000   # good to about 8 minutes (no light-travel correction)
P,T0=2.59679,3559.9472; h=((b-T0+P/2)%P-P/2)*24; i=np.abs(h)<1.45; p,C,r,n=fit(X[~i],D[~i,3],D[~i,4])
q=np.degrees(D[:,1])
A=[]
for j in np.flatnonzero(i): v=D[j,3]-X[j]@p; e=np.sqrt(D[j,4]**2+n*n+X[j]@C@X[j]); pr=np.cos(np.radians(q[j]-155)); print('BTJD %.3f hours %+.2f scan %.0f tel %d left %+.3f+-%.3f, projection on the double %.2f'%(b[j],h[j],q[j]%360,F[j],v,e,pr)); A.append((v,e,pr))
v,e,pr=np.array(A).T; w=pr/e**2; a=(w*pr).sum(); print('shift along the double in the dips: %+.2f +- %.2f mas'%((w*v).sum()/a,a**-.5))
for rho in (40,110):
    for f in (.16,.46): print('separation %d mas, faint share %.2f: expected %.2f mas if the bright star dims, %.2f mas (other way) if the faint one does'%(rho,f,.0159*rho*f,.0159*rho*(1-f)))
