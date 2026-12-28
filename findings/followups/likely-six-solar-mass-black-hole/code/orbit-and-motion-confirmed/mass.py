"""Orbit near 148.75 d: size, mass function by Markov chain; double-star (scan-direction) test; robustness."""
from wob import *
from scipy.optimize import brentq
def chi(P,e,ph,A0,y,s,j,m=None):
    w=1/np.hypot(s,j);A=np.hstack([A0,orbit_cols(d,P/365.25,e,ph*P/365.25)])
    if m is not None:A,y,w=A[m],y[m],w[m]
    p,c=lsq(A,y,w);return p,c
def best(A0,j,m=None,P0=148.76):
    b=(1e9,)
    for P in np.arange(P0-3,P0+3.1,.5):
        for e in(0,.2,.4,.6,.75):
            for ph in np.arange(0,1,.1):
                p,c=chi(P,e,ph,A0,d['y'],d['s'],j,m)
                if c<b[0]:b=(c,P,e,ph,p)
    return b
psi=d['psi'];S2=np.array([np.sin(2*psi),np.cos(2*psi)]).T;S4=np.array([np.sin(4*psi),np.cos(4*psi),np.sin(3*psi),np.cos(3*psi)]).T
def chain(seed,n=9000,zp=.03):
    rng=np.random.default_rng(seed);b=best(B0,.1);x=np.array([b[1],b[2],b[3],np.log(.1)]);st=np.array([.25,.06,.02,.12])
    def lp(x):
        P,e,ph,lj=x
        if not(130<P<170 and 0<=e<.95 and -5<lj<0):return -1e9,None
        j=np.exp(lj);w=1/np.hypot(d['s'],j);A=np.hstack([B0,orbit_cols(d,P/365.25,e,ph*P/365.25)])
        Aw=A*w[:,None];H=Aw.T@Aw;H[2,2]+=0;p=np.linalg.solve(H,Aw.T@(d['y']*w));c=np.sum(((d['y']-A@p)*w)**2)
        s,ld=np.linalg.slogdet(H);return -c/2+np.log(w).sum()-ld/2,(p,H)
    l,q=lp(x);o=[]
    for i in range(n):
        z=x+st*rng.standard_normal(4)*(.7 if i%3 else .15);z[2]%=1;l2,q2=lp(z)
        if np.log(rng.random())<l2-l:x,l,q=z,l2,q2
        if i>1500 and i%6==0:
            p=rng.multivariate_normal(q[0],np.linalg.inv(q[1]));a,inc=campbell(*p[5:9]);o.append([x[0],x[1],np.exp(x[3]),p[2],a,inc,(a/(p[2]+zp))**3/(x[0]/365.25)**2 if p[2]>-.0 else np.nan])
    return o
def m2(F,m1):return brentq(lambda m:m**3/(m1+m)**2-F,1e-3,1e4)
if __name__=='__main__':
    for n_,A0 in(('plain',B0),('+ double-star terms (2 psi)',np.hstack([B0,S2])),('+ 2,3,4 psi',np.hstack([B0,S2,S4]))):
        c1=lsq(A0,d['y'],w0)[1];b=best(A0,j0);print(f"{n_}: chi2 {c1:.1f} -> {b[0]:.1f} gain {c1-b[0]:.1f} at P {b[1]:.1f} e {b[2]} size {campbell(*b[4][-4:])[0]:.3f}")
    c=[lsq(np.hstack([B0,X]),d['y'],w0)[1] for X in(S2,np.hstack([S2,S4]))];print('double-star terms alone lower chi2 by',np.round(c0-np.array(c),1))
    b=best(B0,j0);
    dl=[]
    for i in range(n):
        m=np.arange(n)!=i;c1=lsq(B0[m],d['y'][m],w0[m])[1];dl.append(c1-chi(*b[1:4],B0,d['y'],d['s'],j0,m)[1])
    dl=np.array(dl);print('gain without one pass: lowest',np.sort(dl)[:5].round(1));o2=np.argsort(dl)[:2];m=np.ones(n,bool);m[o2]=0;b2=best(B0,j0,m);print('without the two strongest passes: gain %.1f, P %.1f e %.1f size %.3f parallax %.3f'%(lsq(B0[m],d['y'][m],w0[m])[1]-b2[0],b2[1],b2[2],campbell(*b2[4][-4:])[0],b2[4][2]))
    with Pool(8) as p:Z=np.array(sum(p.map(chain,range(8)),[]))
    np.save('chain.npy',Z);q=lambda x:np.nanpercentile(x,[2.5,16,50,84,97.5]).round(3)
    for i,k in enumerate(('P','e','extra noise','parallax','size mas','tilt','F')):print(k,q(Z[:,i]))
    for M1 in(1.7,2.2,2.7,3.15):
        v=np.array([m2(f,M1) for f in Z[::4,6] if f>0]);print('host',M1,'dark companion',q(v),'P(<3)=%.2f'%np.mean(v<3))
