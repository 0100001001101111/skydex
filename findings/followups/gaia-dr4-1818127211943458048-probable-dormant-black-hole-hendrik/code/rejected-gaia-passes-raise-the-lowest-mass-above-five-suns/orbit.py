"""Orbits for the Gaia passes, with or without ground points. Grid in P,e,phase; the rest is linear and marginalised.
usage: orbit.py tag use_ground(0/1/2) drop_strong(0/1) [noise]"""
import sys,numpy as np
from multiprocessing import Pool
sys.path.insert(0,'.')
from ap import load
I='1818127211943458048'
D=load(I);D=D[~((abs(D[:,0]+2017.5-2019.778)<.003)&(D[:,4]>.3))]   # one pass with 4 of 9 CCDs rejected, 4 mas off
import os
if os.environ.get('AGIS'): D=D[D[:,5]>0]
if os.environ.get('LOOSE'): D[D[:,5]==0,4]=float(os.environ['LOOSE'])
if os.environ.get('SKIP'): D=D[~((abs(D[:,0]+2017.5-float(os.environ['SKIP']))<.003)&(D[:,5]==0))]
s,c,f,t=np.sin(D[:,1]),np.cos(D[:,1]),D[:,2],D[:,0]
def kep(t,P,e,m0):
    M=2*np.pi*(t/P)+m0;E=M+e*np.sin(M)
    for _ in range(60):
        d=(E-e*np.sin(E)-M)/(1-e*np.cos(E));E=E-d
        if abs(d).max()<1e-10:break
    return np.cos(E)-e,(1-e*e)**.5*np.sin(E)
def ground(which):
    import os
    G=np.loadtxt('ground.csv',delimiter=',',skiprows=1,ndmin=2)
    if os.environ.get('CUT'): G=G[eval(os.environ['CUT'],dict(y=G[:,0],s=G[:,5]))]
    return G[G[:,5]<=which] if which else G[:0]
def design(P,e,m0,G):
    X,Y=kep(t,P,e,m0);z=np.zeros(len(s))
    A=np.c_[s,c,f,s*t,c*t,s*X,c*X,s*Y,c*Y]
    if len(G)==0:return A
    g=G[:,0]-2017.5;x,y=kep(g,P,e,m0);o,n=np.ones(len(g)),np.zeros(len(g))
    B=np.r_[A,np.c_[o,n,n,g,n,x,n,y,n],np.c_[n,o,n,n,g,n,x,n,y]]
    if G[:,5].max()>1:   # free constant offset per ZTF band and axis
        C=[np.r_[z,np.where(G[:,5]==b,1.,0)*(k==0),np.where(G[:,5]==b,1.,0)*(k==1)] for b in(2,3) for k in(0,1)];B=np.c_[B,np.array(C).T]
    return B
def semi(q):
    B,A,Gg,F=q[...,5],q[...,6],q[...,7],q[...,8]   # east first
    u=(A*A+B*B+F*F+Gg*Gg)/2;v=A*Gg-B*F
    return np.sqrt(u+np.sqrt(np.maximum(u*u-v*v,0))),v
def mass(a,P,plx,m1=.95):
    k=(a/plx)**3/P**2;m=np.maximum(k,.01)*1.0
    for _ in range(200): m=(k*(m1+m)**2)**(1/3)
    return m
PX,SX=.0,0
def one(a):
    seed,n,noise,G,drop=a;r=np.random.default_rng(seed);keep=np.ones(len(D),bool)
    if drop: keep=abs(D[:,0]+2017.5-drop)>.003
    w=1/np.hypot(D[keep,4],noise);y=D[keep,3]
    if len(G): y=np.r_[y,G[:,1],G[:,3]];w=np.r_[w,1/G[:,2],1/G[:,4]]
    kk=np.r_[keep,np.ones(2*len(G),bool)];out=[]
    # priors: log-flat period 3-60 yr, flat e<0.95, flat phase; size prior: flat in log a (weight a^-4 on the four linear terms), flat positive parallax
    for _ in range(n):
        P=np.exp(r.uniform(np.log(3),np.log(60)));e=r.uniform(0,.95);m0=r.uniform(0,2*np.pi)
        A=design(P,e,m0,G)[kk]*w[:,None];N=A.T@A+np.diag([0]*5+[1e-6]*4+[1e-6]*(A.shape[1]-9))
        try: L=np.linalg.cholesky(N)
        except Exception: continue
        p=np.linalg.solve(N,A.T@(y*w));res=y*w-A@p;x2=res@res
        q=p+np.linalg.solve(L.T,r.normal(size=(N.shape[0],4))).T
        a_,v=semi(q);lw=-x2/2-np.log(L.diagonal()).sum()-4*np.log(a_)+np.where(q[:,2]>.05,0,-1e9)
        for j in range(4): out.append((lw[j],P,e,m0,x2,a_[j],q[j,2],*q[j]))
    return np.array(out)
if __name__=='__main__':
    tag,g,dr=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);noise=float(sys.argv[4]) if len(sys.argv)>4 else .08
    G=ground(g)
    with Pool(9) as p: O=np.concatenate(p.map(one,[(i,12000,noise,G,dr) for i in range(27)]))
    w=np.exp(O[:,0]-O[:,0].max());i=np.random.default_rng(1).choice(len(O),4000,p=w/w.sum());Q=O[i]
    m=mass(Q[:,5],Q[:,1],Q[:,6]);pc=lambda v:'%.2f (%.2f-%.2f)'%tuple(np.percentile(v,[50,2.5,97.5]))
    print(tag,'best chi2 %.1f of %d values'%(O[:,4].min(),len(D)-(dr>0)+2*len(G)),'eff',int(w.sum()**2/(w*w).sum()),'P',pc(Q[:,1]),'e',pc(Q[:,2]),'a',pc(Q[:,5]),'plx',pc(Q[:,6]),'M',pc(m),'<3: %.3f <1.4: %.3f'%((m<3).mean(),(m<1.4).mean()),flush=True)
    np.save(f'd/post_{tag}.npy',np.c_[Q,m])
