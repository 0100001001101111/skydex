"""Repeating-dip search of each star's TESS light curves: box search 0.3-12 d on 30-minute bins, all sectors together; the noise level comes from the same search on the inverted light curve"""
import sys,csv,numpy as np
from multiprocessing import Pool
from ecl import lc
def binn(t,y,w=1/48.):
    i=np.floor(t/w).astype(int);u,k=np.unique(i,return_inverse=True);n=np.bincount(k);return np.bincount(k,t)/n,np.bincount(k,y)/n,n
def srch(t,y,w,PP):
    B=(0,0,0,0)
    for P in PP:
        n=max(20,min(120,int(P*24)));i=((t/P)%1*n).astype(int)%n;W=np.bincount(i,w,n);S=np.bincount(i,w*y,n)
        for h in(2,4,8):
            k=max(1,round(h/24/P*n))
            if k>n//4:continue
            c=np.r_[0,np.cumsum(np.r_[W,W[:k]])];s=np.r_[0,np.cumsum(np.r_[S,S[:k]])];C=c[k:k+n]-c[:n];Z=s[k:k+n]-s[:n]
            v=np.where(C>0,-Z/np.sqrt(np.maximum(C,1e-30)),0);j=v.argmax()
            if v[j]>B[0]:B=(v[j],P,((j+k/2)/n)%1,-Z[j]/C[j],h)
    return B
def run(a):
    tic,name=a;T,Y,Wt=[],[],[]
    for s,t,y in lc(tic):
        if len(t)<100:continue
        t,y,n=binn(t,y);sg=1.48*np.median(abs(y-np.median(y)));g=abs(y)<8*sg if False else np.ones(len(y),bool);T.append(t[g]);Y.append(y[g]-np.median(y[g]));Wt.append(np.full(g.sum(),1/max(sg,30)**2))
    if not T:return name,tic,0
    t,y,w=map(np.concatenate,(T,Y,Wt));m=1/np.sqrt(w);y2=np.clip(y,-30*m,30*m);base=min(np.ptp(t),60)
    f=np.arange(1/12,1/.3,.01/27);PP=1/f
    # per-sector grids are coarse: combine sectors incoherently
    tot=np.zeros(len(PP))
    a_=[srch(t,y2,w,PP) for t,y2,w in [(t[(t>=x[0])&(t<=x[-1])],y2[(t>=x[0])&(t<=x[-1])],w[(t>=x[0])&(t<=x[-1])]) for x in T]]
    b_=[srch(x,-z,q,PP) for x,z,q in zip(T,[np.clip(z,-30/np.sqrt(q[0]),30/np.sqrt(q[0])) for z,q in zip(Y,Wt)],Wt)]
    return name,tic,len(T),[round(float(np.median(1/np.sqrt(q)))) for q in Wt],[(round(float(x[0]),1),round(float(x[1]),3),round(float(x[3])),x[4]) for x in a_],[round(float(x[0]),1) for x in b_]
if __name__=='__main__':
    K={r['source_id']:r['tic'] for r in csv.DictReader(open('tic.csv'))};J=[(K[l.split()[1]],l.split()[0][:34]) for l in open('list.txt')]
    with Pool(8) as p:
        for o in p.imap_unordered(run,J):
            print('==',*o[:4])
            if len(o)>4:
                for d,u in sorted(zip(o[4],o[5]),key=lambda z:-z[0][0])[:6]:print('    dip S/N %5.1f  P %7.3f d  depth %5d ppm  %d h | inverted S/N %5.1f'%(*d,u))
