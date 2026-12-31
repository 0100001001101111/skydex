"""Spin from the spot wave in each sector: best period of a wave with two overtones, and how much better than the orbital period."""
import numpy as np
from multiprocessing import Pool
S=(14,20,21,40,41,47,74); Ps=np.r_[np.arange(2.8,9,.02),4.2588]
def fit(t,y,P): u=2*np.pi*t/P; x=(t-t.mean())/14; A=np.c_[np.ones(len(t)),x,x*x]; A=np.hstack([A]+[np.c_[np.cos(k*u),np.sin(k*u),x*np.cos(k*u),x*np.sin(k*u)] for k in (1,2)]); b=np.linalg.lstsq(A,y,rcond=None)[0]; return np.std(y-A@b)*1e6
def job(s): t,f=np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T; R=np.array([fit(t,f,P) for P in Ps]); i=R[:-1].argmin(); lo=Ps[:-1][R[:-1]<R[:-1].min()*1.1]; return s,Ps[i],lo.min(),lo.max(),R[i],R[-1],np.std(f)*1e6
if __name__=='__main__':
    o=[]
    with Pool(7) as p:
        for x in p.map(job,S): print('S%d best %.2f d (scatter within 10%%: %.2f to %.2f), scatter %.0f, at the orbital period %.0f, before %.0f ppm'%x); o.append(x[1])
    print('middle %.2f, mean %.2f +- %.2f (scatter between sectors)'%(np.median(o),np.mean(o),np.std(o,ddof=1)))
    # control: a pattern locked to the orbit, slowly changing, in the same time stamps
    r=np.random.default_rng(2); c=[]
    for n in range(60):
        t=np.loadtxt('lc_%d.csv'%S[n%6],delimiter=',',skiprows=1).T[0]; x=(t-t.mean())/14; u=2*np.pi*t/4.2588; y=1+sum((r.normal(0,.01)+r.normal(0,.008)*x)*np.cos(k*u)+(r.normal(0,.01)+r.normal(0,.008)*x)*np.sin(k*u) for k in (1,2))+r.normal(0,.002,len(t)); c.append(Ps[np.argmin([fit(t,y,P) for P in Ps[:-1:3]])*3])
    print('planted waves locked to the orbit: found %.2f +- %.2f, longest %.2f'%(np.mean(c),np.std(c),max(c)))
