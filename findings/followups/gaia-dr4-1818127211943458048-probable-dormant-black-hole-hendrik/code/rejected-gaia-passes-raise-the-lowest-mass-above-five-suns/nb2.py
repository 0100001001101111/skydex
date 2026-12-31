"""Neighbours on the same four late-2014 dates that Gaia did not use for the star: position misfit against a path from all other passes."""
import sys,numpy as np
sys.path.insert(0,'.')
from ap import load,base
for lo,hi in((2014.82,2014.84),(2014.90,2014.915),(2014.97,2014.985)):
    R=[];n=us=0
    for s in open('nb.txt').read().split():
        D=load(s);y=D[:,0]+2017.5;q=(y>lo)&(y<hi);u=(D[:,5]>0)&~q
        if q.sum()==0: continue
        X=base(D);w=1/np.hypot(D[:,4],.08);A=X[u]*w[u,None];C=np.linalg.inv(A.T@A);p=C@A.T@(D[u,3]*w[u]);r=D[:,3]-X@p;sg=np.sqrt(1/w**2+np.einsum('ij,jk,ik->i',X,C,X))
        n+=1;us+=(D[q,5]>0).sum();R+=[(r[j],r[j]/sg[j]) for j in np.where(q)[0]]
    R=np.array(R);print(lo,'stars',n,'passes',len(R),'used by Gaia',us,'median miss %.3f mas scatter %.3f scaled %.2f biggest %.2f'%(np.median(R[:,0]),1.48*np.median(abs(R[:,0])),1.48*np.median(abs(R[:,1])),abs(R[:,0]).max()))
D=load('1818127211943458048');y=D[:,0]+2017.5;q=y<2015;u=(D[:,5]>0)&~q;X=base(D);w=1/np.hypot(D[:,4],.08);p=np.linalg.lstsq(X[u]*w[u,None],D[u,3]*w[u],rcond=None)[0]
print('target, miss of a straight path at 2014 passes',np.round((D[:,3]-X@p)[q],2),'used',D[q,5])
