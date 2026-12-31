"""WR 142a: own fit of the Gaia passes. Period search, shuffles, round and eccentric orbits, and the phase of the orbit against the Keck velocities."""
import sys,numpy as np
from multiprocessing import Pool
from ap import load
D0=load('2068434332539101056');J=2017.5
def clean(D):
    X=np.c_[np.sin(D[:,1]),np.cos(D[:,1]),D[:,2],D[:,0]*np.sin(D[:,1]),D[:,0]*np.cos(D[:,1])];g=np.ones(len(D),bool)
    for _ in range(8):
        w=1/np.hypot(D[:,4],.15);p=np.linalg.lstsq(X[g]*w[g,None],D[g,3]*w[g],rcond=None)[0];r=(D[:,3]-X@p);s=1.48*np.median(abs(r[g]));g=abs(r)<6*max(s,.1)
    return g
g=clean(D0);D=D0[g];mjd=D[:,0]*365.25+57936.375   # 2017.5 = MJD 57936.375
sn,cs=np.sin(D[:,1]),np.cos(D[:,1]);B=np.c_[sn,cs,D[:,2],D[:,0]*sn,D[:,0]*cs];y=D[:,3]
def orb(P,n,extra=1):
    f=2*np.pi*(mjd-57912)/P;W=1/np.hypot(D[:,4],n);A=np.c_[B,sn*np.cos(f),sn*np.sin(f),cs*np.cos(f),cs*np.sin(f)]
    if extra==2:A=np.c_[A,sn*np.cos(2*f),sn*np.sin(2*f),cs*np.cos(2*f),cs*np.sin(2*f)]
    q,R=np.linalg.qr(A*W[:,None]);z=q.T@(y*W);return (y*W)@(y*W)-z@z,np.linalg.solve(R,z),R
def noise(P,n=.1):
    for _ in range(30):n=np.clip(n*(orb(P,n)[0]/(len(y)-9))**.5,.005,1)
    return n
if __name__=='__main__':
    print('passes',len(D0),'kept',len(D),'left out',[(round(a[0]+J,3),int(a[5])) for a in D0[~g]])
    n=noise(124.4);W=1/np.hypot(D[:,4],n);q=np.linalg.qr(B*W[:,None])[0];c0=(y*W)@(y*W)-((q.T@(y*W))**2).sum()
    F=np.arange(1/1500,1/20,1/2000/8);c=np.array([orb(1/f,n)[0] for f in F]);i=np.argsort(c)
    print('extra error %.3f mas; no orbit chi2 %.0f of %d; best %.0f at P %.1f'%(n,c0,len(y)-5,c.min(),1/F[c.argmin()]));far=abs(F-F[c.argmin()])>1/2000;print('best other period: chi2 %.0f at %.1f d'%(c[far].min(),1/F[far][c[far].argmin()]))
    G=np.arange(120,129,.02);c=np.array([orb(P,n)[0] for P in G]);b=c.argmin();ok=G[c<c.min()+1];print('fine: P %.2f (%.2f-%.2f) chi2 %.1f of %d; with a second harmonic %.1f (4 more numbers)'%(G[b],ok.min(),ok.max(),c.min(),len(y)-10,min(orb(P,n,2)[0] for P in G)))
    for P in(124.34,124.82,124.97):print('  P %.2f chi2 +%.1f'%(P,orb(P,n)[0]-c.min()))
    # line of nodes, tilt, phase for a round orbit
    r=np.random.default_rng(1);o=[]
    pw=np.exp(-(c-c.min())/2);pw/=pw.sum()
    for _ in range(6000):
        P=r.choice(G,p=pw);x2,th,R=orb(P,n);th=th+np.linalg.solve(R,r.normal(size=9));Ec,Es,Nc,Ns=th[5:9]
        # position = V1 cos f + V2 sin f ; tilt from the two axes of the ellipse
        M=np.array([[Nc,Ns],[Ec,Es]]);U,S,Vt=np.linalg.svd(M);inc=np.degrees(np.arccos(S[1]/S[0]));node=np.degrees(np.arctan2(U[1,0],U[0,0]))%180
        # star on the long axis = passing the nodes = largest speed along the sight line (away or towards)
        t=np.arctan2(Vt[0,1],Vt[0,0])/2/np.pi*P;t=(t+P/4)%(P/2)-P/4;o.append((P,S[0],inc,node,57912+t,th[2],np.linalg.det(M)))
    o=np.array(o);np.save('d/post.npy',o);p=lambda k:'%.3f (%.3f-%.3f)'%tuple(np.percentile(o[:,k],[50,16,84]));print('P',p(0),'size',p(1),'tilt from pole',p(2),'node',p(3),'parallax',p(5),'sense',np.mean(o[:,6]>0))
