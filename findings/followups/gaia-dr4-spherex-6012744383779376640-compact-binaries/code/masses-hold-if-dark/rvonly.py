"""Speeds alone: period, e, K."""
from jf import *
for k in('kd','k2','imp'):
    d=load(k);P0=S[k][3]
    def r(q,sv=0):
        P,e,T,w=np.exp(q[0]),q[1],q[2],q[3];E=kepler(2*np.pi*((d['tv']-T)/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));A=np.array([np.ones(len(nu)),np.cos(nu+w)+e*np.cos(w)]).T/d['sv'][:,None];p,*_=np.linalg.lstsq(A,d['v']/d['sv'],rcond=None);return (d['v']/d['sv']-A@p),p,np.linalg.inv(A.T@A)
    b=None
    for e in(.05,.4):
        for T in np.arange(0,1,.1):
            for w in(0,1.57,3.1,4.7):
                x=least_squares(lambda q:r(q)[0],[np.log(P0),e,T*P0,w],bounds=([np.log(P0*.97),0,-9,-9],[np.log(P0*1.03),.9,9,12]))
                if b is None or x.cost<b.cost:b=x
    J=np.linalg.pinv(b.jac.T@b.jac);res,p,C=r(b.x);print(k,len(d['v']),'speeds chi2 %.1f P %.3f+-%.3f e %.3f+-%.3f K %.2f+-%.2f'%(2*b.cost,np.exp(b.x[0])*365.25,np.exp(b.x[0])*365.25*J[0,0]**.5,b.x[1],J[1,1]**.5,abs(p[1]),C[1,1]**.5),'median error %.2f'%np.median(d['sv']))
