# 5340036987808434560 at 13.1011 d: shape held at the value Gaia finds from the positions (e 0.15) and at round
import numpy as np,red
from scipy.optimize import least_squares
from vel import load,shape
from sky import fit,comp,post,H
s='5340036987808434560'; t,v,e=load(s); t=t-1802.5; d,_=red.load('ep/EPOCH_ASTROMETRY.'+s); rng=np.random.default_rng(4)
for ec in(0.,.147,.3):
    best=None; j=8.
    for _ in range(6):
        w=1/np.hypot(e,j); f=lambda p:(v-p[0]-p[1]*shape(t,13.1011*(1+p[2]*1e-4),p[3]*13.1011,ec,p[4]))*w
        if best is None: best=min((least_squares(f,[0,40,0,t.mean()/13.1011+a,b]) for a in np.arange(0,1,.2) for b in((0,2,4) if ec else (0,))),key=lambda q:q.cost)
        else: best=least_squares(f,best.x)
        j=max(1,j*np.sqrt(2*best.cost/(len(t)-5)))
    p=best.x; J=np.sqrt(np.diag(np.linalg.pinv(best.jac.T@best.jac))); K=abs(p[1]); om=p[4]+(np.pi if p[1]<0 else 0); P=13.1011*(1+p[2]*1e-4); q,I,ns,Nv,g=fit(d,P,p[3]*13.1011,ec); a1=K*P*86400*np.sqrt(1-ec*ec)/2/np.pi/1.495979e8*q[2]; af,i_f,_=post(q[5:],I[5:,5:],a1,0,om,rng,False); a,i,c2=post(q[5:],I[5:,5:],a1,J[1]/K,om,rng,True); it=np.minimum(i,180-i); m=[comp(.37*(1+.05*rng.normal()),P,K+J[1]*rng.normal(),ec,np.sin(np.radians(x))) for x in it[:1500]]
    print('e %.2f: K %.1f+-%.1f, extra noise %.1f, rms %.1f | sky gain %.0f, needed %.3f, size on the sky %s mas, seen/needed %s | tilt %s companion %s chi2 %.1f'%(ec,K,J[1],j,(f(p)/w).std(),g,a1,H(af)[1:4],H(af*np.sin(np.radians(i_f))/a1),H(it),H(m),c2))
