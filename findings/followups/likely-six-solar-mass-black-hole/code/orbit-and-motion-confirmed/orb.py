"""orbit samples from positions with angles, for the speed test"""
from mass import *
def ch(seed,n=5000):
    rng=np.random.default_rng(seed);b=best(B0,.05);x=np.array([b[1],b[2],b[3]]);l=None;o=[]
    j=.03;w=1/np.hypot(d['s'],j)
    def ev(x):
        P,e,ph=x
        if not(140<P<158 and 0<=e<.9):return -1e9,None
        A=np.hstack([B0,orbit_cols(d,P/365.25,e,ph*P/365.25)])*w[:,None];H=A.T@A;p=np.linalg.solve(H,A.T@(d['y']*w));return -np.sum((d['y']*w-A@p)**2)/2-np.linalg.slogdet(H)[1]/2,(p,H)
    l,q=ev(x)
    for i in range(n):
        z=x+rng.standard_normal(3)*np.array([.25,.06,.02])*(.7 if i%3 else .2);l2,q2=ev(z)
        if np.log(rng.random())<l2-l:x,l,q=z,l2,q2
        if i>800 and i%8==0:
            p=rng.multivariate_normal(q[0],np.linalg.inv(q[1]));B,G,A,F=p[5:9];a,inc=campbell(B,G,A,F)
            wpO=np.arctan2(B-F,A+G);wmO=np.arctan2(-B-F,A-G);om=(wpO+wmO)/2
            P=x[0]/365.25;K=4.740470464*2*np.pi*a/(p[2]+.03)*np.sin(np.radians(inc))/P/np.sqrt(1-x[1]**2);o.append([P,x[1],x[2]*P,om,K,(a/(p[2]+.03))**3/P**2])
    return o
if __name__=='__main__':
    with Pool(8) as p:o=np.array(sum(p.map(ch,range(8)),[]))
    np.save('orb.npy',o);print(len(o),'expected K for a dark companion',np.percentile(o[:,4],[2.5,16,50,84,97.5]).round(0),'e',np.percentile(o[:,1],[16,50,84]).round(2))
