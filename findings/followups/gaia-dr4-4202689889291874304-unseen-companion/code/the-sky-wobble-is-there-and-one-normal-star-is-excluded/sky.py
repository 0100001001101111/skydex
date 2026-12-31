"""Sky positions: neighbour's pull, then the orbit of the speeds, all passes and clean ones"""
from common import *
from rv import best
X0=np.c_[S,C,pf,S*tr,C*tr]
def orb(p): P,_,_,h,k,ph=p; e=np.hypot(h,k); E=kep(ta,P,e,ph*P); return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def solve(Y,m,n0=.1,fl=True):
    n=n0
    for _ in range(40):
        w=1/np.hypot(ea[m],n); A=Y[m]*w[:,None]; Ci=np.linalg.inv(A.T@A); p=Ci@(A.T@(ya[m]*w)); r=(ya[m]-Y[m]@p)*w
        if not fl: break
        n=max(.02,n*np.sqrt((r**2).sum()/max(m.sum()-Y.shape[1],1)))
    return p,Ci,(r**2).sum(),n,ya-Y@p
pull=lambda s:eta*np.exp(-eta**2/4/s**2)
if __name__=='__main__':
    p=best(np.ones(len(v),bool)); x,z=orb(p); T=np.c_[C*x,S*x,C*z,S*z]; far=abs(eta)>250
    print('passes',len(ta),'blended flag',bl.sum(),'neighbour closer than 250 mas along the scan',(~far).sum()); print('blended eta range',np.sort(abs(eta[bl]))[[0,-1]],'others',np.sort(abs(eta[~bl]))[[0,1,2,3]])
    for nm,m in (('all',np.ones(len(ta),bool)),('clean',~bl)):
        for t2,Y in (('no orbit',X0),('orbit',np.c_[X0,T])):
            q=solve(Y,m); print(nm,m.sum(),t2,'scatter needed %.3f mas; parallax %.3f+-%.3f'%(q[3],q[0][2],q[1][2,2]**.5),'pm',q[0][3:5].round(2),'ABFG' if len(q[0])>5 else '',q[0][5:].round(2),(np.diag(q[1])[5:]**.5).round(2))
        for s in (30,45,60,80,110,150):
            Y=np.c_[X0,T,pull(s)]; q=solve(Y,m); print('   with neighbour pull width %d: scatter %.3f, pull %.4f +- %.4f, parallax %.3f, ABFG'%(s,q[3],q[0][9],q[1][9,9]**.5,q[0][2]),q[0][5:9].round(2)) if nm=='all' else None
