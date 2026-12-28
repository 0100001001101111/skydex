"""Position wobble of Gaia DR4 4306843262838331008: period search, orbit at 148.75 d, mass function, noise tests."""
import csv,sys,numpy as np
csv.field_size_limit(10**9)
from orbit import reduce_epochs,base,orbit_cols,lsq,campbell
from multiprocessing import Pool
d=reduce_epochs(list(csv.DictReader(open('EA.csv'))));t=d['t'];n=len(t)
B0=base(d)
def noise(y,A):
    # extra noise so that chi2 = degrees of freedom for model A
    lo=0
    for j in np.r_[0,np.geomspace(.005,2,120)]:
        w=1/np.hypot(d['s'],j);p,c=lsq(A,y,w)
        if c<=len(y)-A.shape[1]:return j
    return 2
freq=np.arange(1/9.,1/.05,1/(6*np.ptp(t)))
EG=(0,.3,.55,.75);TG=8
def scan(y,w,ecc=True,fr=freq):
    Q,_=np.linalg.qr(B0*w[:,None]);r0=y*w;r0=r0-Q@(Q.T@r0);c0=r0@r0;out=np.zeros(len(fr))
    for i,f in enumerate(fr):
        P=1/f
        for e in(EG if ecc else (0,)):
            for k in range(TG if e else 1):
                A=orbit_cols(d,P,e,k*P/TG)*w[:,None];A=A-Q@(Q.T@A);q,_=np.linalg.qr(A);g=c0-r0@r0+(q.T@r0)@(q.T@r0)
                if g>out[i]:out[i]=g
    return c0,out
def job(a):
    s,mode=a;rng=np.random.default_rng(s);w=1/np.hypot(d['s'],J)
    y=B0@p0+rng.normal(0,1/w) if mode=='noise' else B0@p0+rng.permutation(R0*w)/w
    c0,o=scan(y,w,fr=freq[::2]);return o.max()
j0=noise(d['y'],B0);w0=1/np.hypot(d['s'],j0);J=j0
p0,c0=lsq(B0,d['y'],w0);R0=d['y']-B0@p0
if __name__=='__main__':
    print('passes',n,'span',t.min().round(2),t.max().round(2),'median error',np.median(d['s']).round(3),'extra noise without orbit',round(j0,3),'parallax',p0[2].round(3))
    c,o=scan(d['y'],w0);k=np.argsort(-o);seen=[]
    for i in k:
        P=365.25/freq[i]
        if all(abs(P/q-1)>.02 for q in seen):seen.append(P);print('  period %.2f d gain %.1f'%(P,o[i]))
        if len(seen)>7:break
    i=np.argmin(abs(365.25/freq-148.75));print('gain near 148.75:',o[max(0,i-3):i+4].max().round(1),'of chi2',round(c,1))
    with Pool(9) as p:
        for m in('noise','shuffle'):
            z=np.array(p.map(job,[(s,m) for s in range(72)]));print(m,'best gains: median %.1f, 95%% %.1f, max %.1f; as good as the real best %d/72'%(np.median(z),np.percentile(z,95),z.max(),np.sum(z>=o.max())))
