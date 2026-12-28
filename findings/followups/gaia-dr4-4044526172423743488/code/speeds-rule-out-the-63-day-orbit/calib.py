"""Speeds at their real times against every 62.9-day (or 181-day) orbit that the sky allows. The score is how much better a constant speed fits. Planted data show what the score means."""
from hot import *
from multiprocessing import Pool
def chain(q0,st,n=30000,seed=1):
    rng=np.random.default_rng(seed);cur=np.array(q0,float);cc=lin(cur)[0];Q=[];C=[]
    for k in range(n):
        x=cur+rng.normal(size=3)*st
        if 0<=x[1]<.9:
            c=lin(x)[0]
            if rng.random()<np.exp((cc-c)/2):cur,cc=x,c
        if k>3000 and k%90==0:Q.append(cur);C.append(cc)
    return Q,np.array(C)
G=np.arange(-200,140,4.)
def L(v,M,extra):   # min over the mean speed, for each model row
    s=np.hypot(d['sv'],extra);r=v[None,None,:]-M[:,None,:]-G[None,:,None];return (-2*np.log(.95*np.exp(-.5*(r/s)**2)/s/2.5066+.05/400).sum(2)).min(1)
def score(v,extra):return (C+np.r_[L(v,M,extra)]).min()-(C.min()+L(v,0*M[:1],extra)[0])
def one(a):
    seed,extra,kind=a;rng=np.random.default_rng(seed);m=M[rng.integers(len(M))] if kind else 0*M[0];v=m+rng.normal(size=10)*np.hypot(d['sv'],extra)
    if rng.random()<.4:v[rng.integers(10)]+=rng.normal()*150    # wild point, as in the real data
    return score(v,extra)
if __name__=='__main__':
    q0=np.load('q.npy');q1=min((best(181/365.25,(.1,.5),.03),),key=lambda r:r[0])[1];q1=[.4965,.05,q1[2]]
    for nm,q,st in(('62.9 d',q0,[.0001,.05,.004]),('181 d',q1,[.002,.08,.02])):
        Q,c=chain(q,st);m=np.array([rvshape(x,lin(x)[1])[0] for x in Q]);K=np.array([rvshape(x,lin(x)[1])[1] for x in Q]);M=np.r_[m,-m];C=np.r_[c,c];print(nm,'orbits',len(Q),'speed of the star %.0f (%.0f to %.0f) km/s'%tuple(np.percentile(K,[50,2.5,97.5])))
        for extra in(0.,10.,20.):
            real=score(d['v'],extra)
            with Pool(8) as p:A=np.array(p.map(one,[(s,extra,1) for s in range(500)],chunksize=20));B=np.array(p.map(one,[(s,extra,0) for s in range(500)],chunksize=20))
            print('  extra scatter %d: real score %+.1f | planted orbit: median %+.1f, at least as high as real in %.1f%% | planted constant speed: median %+.1f, at least as high in %.1f%%'%(extra,real,np.median(A),100*np.mean(A>=real),np.median(B),100*np.mean(B>=real)))
