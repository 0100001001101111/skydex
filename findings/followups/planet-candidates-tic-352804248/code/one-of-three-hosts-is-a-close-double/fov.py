"""Does the left-over position depend on which of Gaia's two telescopes looked, and on the scan direction?
Model: path + for each telescope a quadratic form in the scan direction (6 numbers). A blended double does this, a single star does not."""
import numpy as np,sys,csv
from ap import load,base,fit,csv as _c
def ids(s):
    return [int(r['transit_id']) for r in csv.DictReader(open(f'd/EPOCH_ASTROMETRY_{s}.csv'))]
def fovs(s,D):
    m={}
    from ap import tup
    for r in csv.DictReader(open(f'd/EPOCH_ASTROMETRY_{s}.csv')):
        t=np.nanmedian(tup(r['obs_time_tcb']))/1e9/86400/365.25-7.5 if r['obs_time_tcb'] else np.nan; m[round(t,7)]=(int(r['transit_id'])>>15)&3
    return np.array([m[round(t,7)] for t in D[:,0]])
def forms(D,F): s,c=np.sin(D[:,1]),np.cos(D[:,1]); Q=np.c_[s*s,2*s*c,c*c]; return np.c_[Q*(F==1)[:,None],Q*(F!=1)[:,None]]
if __name__=='__main__':
    s='2665201037380345472'; D=load(s); F=fovs(s,D); print('passes per telescope',(F==1).sum(),(F!=1).sum()); X=base(D)
    p,C,r,n=fit(X,D[:,3],D[:,4]); print('path only: left over %.3f mas'%n); print('mean left over: telescope 1 %+.3f, telescope 2 %+.3f'%(r[F==1].mean(),r[F!=1].mean()))
    Z=np.c_[X,(F==1)*1.-(F!=1)]; p,C,r,n=fit(Z,D[:,3],D[:,4]); print('path + constant step: left over %.3f, step %.3f+-%.3f'%(n,p[5],C[5,5]**.5))
    Z=np.c_[X,forms(D,F)]; p,C,r,n=fit(Z,D[:,3],D[:,4]); print('path + form per telescope: left over %.3f, parallax %.3f+-%.3f pm %.3f %.3f'%(n,p[2],C[2,2]**.5,p[3],p[4])); print(' forms',p[5:].round(3),'+-',np.sqrt(np.diag(C)[5:]).round(3))
    d=p[5:8]-p[8:11]; M=np.array([[d[0],d[1]],[d[1],d[2]]]); w,V=np.linalg.eigh(M); print(' difference of the telescopes, main directions',w.round(3),[round(np.degrees(np.arctan2(V[0,i],V[1,i]))%180,1) for i in(0,1)])
