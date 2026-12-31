"""Is the 1,296-day Gaia orbit real? Own fit of the passes: straight path, orbit, best period, shuffled residuals, eclipse passes out."""
import sys,numpy as np
from multiprocessing import Pool
from ap import load
I='5946634872788140416';D=load(I);D=D[~((D[:,5]==0)&(np.minimum(abs(D[:,0]*365.25+936.875-883.3),abs(D[:,0]*365.25+936.875-1557.2))<.15))];t=D[:,0]*365.25+936.875;sn,cs=np.sin(D[:,1]),np.cos(D[:,1])
def kp(P,T0,e):
    M=2*np.pi*(t-T0)/P;E=M+e*np.sin(M)
    for _ in range(50):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,(1-e*e)**.5*np.sin(E)
B=np.c_[sn,cs,D[:,0]*sn,D[:,0]*cs,D[:,2]];N=.03;W=1/np.hypot(D[:,4],N);Bw=B*W[:,None];Q=np.linalg.qr(Bw)[0]
PS=np.unique(np.round(1/np.arange(1/3000,1/60,1/2400/4),1));ES=(0,.3,.6)
def grid(PS,ES,F):
    o=[]
    for P in PS:
        for e in ES:
            for f in(F if e else(0,)):
                X,Y=kp(P,f*P,e);Z=np.c_[X*sn,X*cs,Y*sn,Y*cs]*W[:,None];Z=Z-Q@(Q.T@Z);q=np.linalg.qr(Z)[0];o.append((P,e,f,q))
    return o
G=None
def run(y):
    y=y-Q@(Q.T@y);c=y@y;v=[((q.T@y)**2).sum() for _,_,_,q in G];j=int(np.argmax(v));return c,v[j],G[j][:3]
if __name__=='__main__':
    print('passes',len(D),'used by Gaia',(D[:,5]>0).sum());G=grid(PS,ES,np.arange(0,1,.125));y=D[:,3]*W;c,g,p=run(y);print('straight path chi2 %.0f of %d; best orbit takes %.0f away at P %.0f e %.1f'%(c,len(D)-5,g,p[0],p[1]))
    y0=y-Q@(Q.T@y);rng=np.random.default_rng(1);n=300
    with Pool(9) as pl:S=pl.map(run,[Q@(Q.T@y)+y0[rng.permutation(len(y))] for _ in range(n)],chunksize=5)
    s=np.array([x[1]/x[0] for x in S]);print('share of misfit removed: real %.2f; shuffled residuals median %.2f, highest of %d %.2f'%(g/c,np.median(s),n,s.max()))
    V={}
    for (P,e,f,q) in G:V[P]=max(V.get(P,0),((q.T@y0)**2).sum())
    k=sorted(V,key=lambda a:-V[a]);print('best periods',[(a,round(V[a],0)) for a in k[:12]])
    G2=grid(np.arange(1100,1500,10),np.arange(0,.95,.05),np.arange(0,1,.04));v=np.array([((q.T@y0)**2).sum() for *_,q in G2]);w=np.exp((v-v.max())/2);w/=w.sum();PP=np.array([x[:3] for x in G2]);print('fine: P %.0f +- %.0f e %.2f +- %.2f; chi2 left %.0f of %d'%((w@PP[:,0]),(w@PP[:,0]**2-(w@PP[:,0])**2)**.5,w@PP[:,1],(w@PP[:,1]**2-(w@PP[:,1])**2)**.5,c-v.max(),len(D)-12))
    dph=lambda o:(t-2096.8+0-1802.5*0-o+21.2343/2)%21.2343-21.2343/2
