"""Does the star swell towards its companion? Wave with two peaks per orbit in the light outside the dips, fitted together with slow changes; other periods and planted waves as controls"""
import numpy as np,pandas as pd
from multiprocessing import Pool
from tess import load,S,mad
K=pd.read_csv('clock.csv'); K=K[K.circle==2.].set_index('star'); MR=dict(P1=(.84,.875),P2=(.91,.912),P3=(.70,.729))
def data(n,ap):
    D=[]; k=K.loc[n]
    for s in(56,83):
        t,f,_=load(n,s,ap); b=np.floor(t*72).astype(int); u,i,c=np.unique(b,return_inverse=True,return_counts=True); T=np.bincount(i,t)/c; F=np.bincount(i,f)/c; g=c>=3; T,F=T[g],F[g]; x=(T-k['T']+k.P/2)%k.P-k.P/2; o=np.abs(x)>(k.T14h/48+.02); D.append((T[o],F[o]))
    return D
def amp(D,P,T0,plant=0.,knot=2.):
    N=Dn=0
    for t,f in D:
        ph=2*np.pi*(t-T0)/P; f=f-plant*np.cos(2*ph); seg=np.cumsum(np.r_[0,np.diff(t)>.4]); B=[]
        for u in np.unique(seg):
            m=seg==u; a,b=t[m][0],t[m][-1]; q=max(2,int(np.ceil((b-a)/knot))+1); G=np.linspace(a,b+1e-6,q)
            for i in range(q): z=np.zeros(len(t)); z[m]=np.interp(t[m],G,np.eye(q)[i]); B.append(z)
        X=np.column_stack([-np.cos(2*ph),np.sin(2*ph),np.sin(ph),np.cos(ph)]+B); g=np.ones(len(t),bool)
        for _ in range(4): p,*_r=np.linalg.lstsq(X[g],f[g],rcond=1e-9); r=f-X@p; g=np.abs(r)<3.5*mad(r[g])
        C=np.linalg.pinv(X[g].T@X[g])[0,0]*r[g].var(); N+=p[0]/C; Dn+=1/C
    return N/Dn*1e6,Dn**-.5*1e6
def one(a):
    n,ap=a; k=K.loc[n]; D=data(n,ap); r=amp(D,k.P,k['T']); per=[p for p in np.concatenate([np.linspace(.7,.93,25),np.linspace(1.08,1.4,35)])*k.P]; W=np.array([amp(D,p,k['T']+u*p)[0] for p in per for u in(0,.125)]); pl=amp(D,k.P,k['T'],.0006)[0]-r[0]; return n,ap,*r,mad(W),np.std(W),pl/600
if __name__=='__main__':
    with Pool(9) as p: R=p.map(one,[(n,a) for n in S for a in(1.5,2.,2.8)])
    for n,ap,v,e,sd,sd2,pl in R:
        M,Rs=MR[n]; aR=4.2083*M**(1/3)*K.P[n]**(2/3)/Rs; per100=1.3*(100/1047.6/M)*aR**-3*1e6; E=max(e,sd,sd2)/pl; v=v/pl; print('%s circle %.1f: %+.0f+-%.0f ppm (formal %.0f; planted wave comes back at %.2f) | a companion of 100 Jupiters gives %.0f ppm | 3 sigma limit about %.0f Jupiters'%(n,ap,v,E,e,pl,per100,100*(max(v,0)+3*E)/per100))
