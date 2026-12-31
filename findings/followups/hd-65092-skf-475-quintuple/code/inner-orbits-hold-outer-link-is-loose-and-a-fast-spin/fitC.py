"""Star C of HD 65092: joint fit of Gaia positions and speeds; bootstrap, shuffled speeds, masses, dates."""
import joint74 as J,numpy as np,sys
from joint74 import *
from multiprocessing import Pool
from astropy.time import Time
q0=np.array([966.27,401.57,.7537,np.radians(319.5),np.radians(126.77),np.radians(65.6),2.791]); na=len(tb); V0=v.copy(); S0=s0.copy(); JV=.3
def g(tied=True,flip=0,**k): q=q0.copy(); q[3]+=np.pi*flip; q[4]+=np.pi*flip; return fit(tied,q0=np.r_[q,[7.2]] if not tied else q,jv=JV,**k)
F=0
def sh(s):
    r=np.random.default_rng(s); J.v=V0[r.permutation(len(V0))]; q,C_,f,b=g(False,F); J.v=V0; return q[7],(f[na:]**2).sum()
def bt(s):
    r=np.random.default_rng(s); q,_,_,b=g(True,F,ka=np.sqrt(r.multinomial(na,np.ones(na)/na)),kv=np.sqrt(r.multinomial(len(t),np.ones(len(t))/len(t)))); M1=r.normal(1.39,.07); m=mass(q[6],b[2],q[0],M1); a=((M1+m)*(q[0]/365.25)**2)**(1/3); return [*q[:3],np.degrees(q[5]),q[6],b[2],K_of(q[6],q[5],q[0],q[2],b[2]),m,a,a*(1-q[2]),a*(1+q[2]),*[q[1]+n*q[0] for n in(4,5)]]
if __name__=='__main__':
    print('passes',na,'speeds',len(t),'median err %.2f'%np.median(s0))
    for fl in(0,1):
        for tied in(True,False):
            q,Cc,f,b=g(tied,fl); e=np.sqrt(np.diag(Cc)); print('direction',fl,'tied' if tied else 'free','chi2 pos %.1f speed %.1f'%((f[:na]**2).sum(),(f[na:]**2).sum()),'P %.2f+-%.2f tp %.2f+-%.2f e %.4f+-%.4f i %.2f+-%.2f a %.3f+-%.3f plx %.3f'%(q[0],e[0],q[1],e[1],q[2],e[2],np.degrees(q[5]),np.degrees(e[5]),q[6],e[6],b[2]),'K(size) %.2f'%K_of(q[6],q[5],q[0],q[2],b[2]),'' if tied else 'K free %.2f+-%.2f'%(q[7],e[7]))
            if tied and (fl==0 or (f[na:]**2).sum()<c0): F=fl; c0=(f[na:]**2).sum()
    w=1/np.hypot(s0,JV)**2; m=(w*v).sum()/w.sum(); print('chosen direction',F,'speeds, constant chi2 %.1f'%((w*(v-m)**2).sum()))
    globals()['F']=F
    with Pool(9) as p: B=np.array(p.map(bt,range(90),chunksize=3)); H=np.array(p.map(sh,range(180),chunksize=5))
    print('shuffled speeds: K mean %.2f sd %.2f, reach 7: %d of 180, best chi2 %.1f'%(H[:,0].mean(),H[:,0].std(),(H[:,0]>=7).sum(),H[:,1].min()))
    for n,x in zip('P tp e tilt size plx K M2 a closest widest next4 next5'.split(),B.T): print('%8s %.3f (%.3f to %.3f)'%(n,*np.percentile(x,[50,16,84])),Time(T0+np.median(x),format='jd').iso[:10] if n in('tp','next4','next5') else '')
