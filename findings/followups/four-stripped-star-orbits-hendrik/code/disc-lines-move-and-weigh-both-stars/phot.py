# Gaia brightness of the four stars: strongest periods, and the wave at the orbit and half of it
import numpy as np,os
from waves import gaia,rob
from rvs import N
P={'SS406':111.6,'LS1324':57.59,'TYC6558':48.17,'TYC9028':14.833}
if __name__=='__main__':
    for s,i in N.items():
        f='ep/EPOCH_PHOTOMETRY.'+i
        if not os.path.exists(f): print(s,'missing'); continue
        for b,(t,m,_) in gaia(f).items():
            F=np.arange(1/400,1/3,1/2000/6); m=m-np.median(m); v=np.clip(m,-5*np.std(m),5*np.std(m)); A=np.array([np.linalg.lstsq(np.c_[np.ones(len(t)),np.cos(2*np.pi*q*t),np.sin(2*np.pi*q*t)],v,rcond=None)[1][0] for q in F]); T=((v-v.mean())**2).sum(); pw=1-A/T; k=np.argsort(-pw); pk=[]
            for j in k:
                if all(abs(F[j]-F[l])>1.5/2000 for l in pk): pk.append(j)
                if len(pk)==4: break
            w=2*np.pi*t/P[s]; p,sc,C,_=rob(np.c_[np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w),np.ones(len(t))],m); print(s,b,len(t),'spread %.4f'%np.std(m),'peaks',[(round(1/F[j],2),round(pw[j],2)) for j in pk],'| orbit wave %.4f half-orbit wave %.4f +- %.4f, rest %.4f'%(np.hypot(*p[:2]),np.hypot(*p[2:4]),C[2,2]**.5,sc))
