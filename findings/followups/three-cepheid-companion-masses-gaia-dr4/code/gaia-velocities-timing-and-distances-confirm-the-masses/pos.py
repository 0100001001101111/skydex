"""Gaia passes: tilt with every orbit element except tilt, node and size taken from the velocities (timing included, which the entry left free)."""
import sys,numpy as np
from ap import load
from stars import S
def kepXY(t,P,T0,e):
    M=2*np.pi*(t-T0)/P;E=M+e*np.sin(M)
    for _ in range(60):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,(1-e*e)**.5*np.sin(E)
def prep(k,agis=False):
    D=load(S[k]['id']);return D[D[:,5]>0] if agis else D
def scan(D,s,noise,el=None,vim=None,I=np.arange(1.,180.),O=np.arange(0,360,3.),px=None):
    P,T0,e,w=el or(s['P'],s['T0'],s['e'],np.radians(s['w']));t=D[:,0]*365.25+2737.875+55197.5+1.75*0;   # 2017.5 = JD 2457936.875
    t=D[:,0]*365.25+57936.875-.5+.5-0
    X,Y=kepXY(t,P,T0,e);sn,cs=np.sin(D[:,1]),np.cos(D[:,1]);W=1/np.hypot(D[:,4],noise)
    B=np.c_[sn,cs,D[:,0]*sn,D[:,0]*cs,D[:,2]]
    if vim is not None:B=np.c_[B,sn*vim,cs*vim]
    y=D[:,3]*W;B=B*W[:,None]
    if px: B=np.r_[B,[np.eye(B.shape[1])[4]/px[1]]];y=np.r_[y,px[0]/px[1]]
    Q,_=np.linalg.qr(B);yr=y-Q@(Q.T@y);C=np.full((len(I),len(O)),np.nan);A_=C.copy();ii,oo=np.radians(I),np.radians(O)
    for a,i in enumerate(ii):
        ci=np.cos(i);cO,sO,cw,sw=np.cos(oo),np.sin(oo),np.cos(w),np.sin(w)
        A,Bb,Fq,G=cw*cO-sw*sO*ci,cw*sO+sw*cO*ci,-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci
        z=(np.outer(X,A)+np.outer(Y,Fq))*cs[:,None]+(np.outer(X,Bb)+np.outer(Y,G))*sn[:,None];z=z*W[:,None]
        if px: z=np.r_[z,np.zeros((1,len(oo)))]
        z=z-Q@(Q.T@z);zz=(z*z).sum(0);zy=yr@z;am=np.maximum(zy/zz,0);C[a]=yr@yr-2*am*zy+am*am*zz;A_[a]=am
    return C,A_,I,O,yr@yr,len(y)-B.shape[1]-3
def noise(D,s):
    n=.05
    for _ in range(12):
        c=scan(D,s,n,I=np.arange(5,180,5.),O=np.arange(0,360,10.));n=np.clip(n*(np.nanmin(c[0])/c[5])**.5,.005,1)
    return n
def summ(C,A,I,O):
    m=np.unravel_index(np.nanargmin(C),C.shape);pr=C.min(1);b=C.min();r=lambda d:(I[pr<b+d].min(),I[pr<b+d].max());return I[m[0]],O[m[1]],A[m],b,r(1),r(9)
if __name__=='__main__':
    for k,s in S.items():
        for ag in(False,True):
            D=prep(k,ag);n=noise(D,s);C,A,I,O,c0,df=scan(D,s,n);x=summ(C,A,I,O);print(k,'used only' if ag else 'all passes',len(D),'noise %.3f; no orbit chi2 %.0f -> %.0f of %d; tilt %.0f (1s %.0f-%.0f, 3s %.0f-%.0f) node %.0f size %.3f mas'%(n,c0,x[3],df,x[0],*x[4],*x[5],x[1],x[2]))
        D=prep(k);n=noise(D,s)
        T=np.arange(-.5,.5,.02)*s['P'];v=np.array([scan(D,s,n,(s['P'],s['T0']+d,s['e'],np.radians(s['w'])),I=np.arange(5,180,5.),O=np.arange(0,360,8.))[0].min() for d in T]);j=v.argmin();ok=T[v<v.min()+1];print('   timing free: best shift %.0f d (1s %.0f to %.0f) of period %.0f; chi2 at the published time +%.1f'%(T[j],ok.min(),ok.max(),s['P'],v[abs(T).argmin()]-v.min()))
        fx=None
