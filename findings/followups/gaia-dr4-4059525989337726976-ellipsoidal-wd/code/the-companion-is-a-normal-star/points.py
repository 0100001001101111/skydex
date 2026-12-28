"""Points of the plot: star 4059525989337726976, Gaia G and TESS (offset and slope per sector and the small extra waves removed), best star model and best compact model"""
import sys;sys.argv=['con.py','4','ms','--wave','--more']
import con as C,numpy as np
L=C.L;gr=np.linspace(-.25,.75,101)
def mod(tr):
    C.mode=tr;p=np.load(f'par_4_{tr}.npy').copy()
    if tr=='compact':p[3]=.0101;p[4:7]=-5.9
    else:
        M2=C.mms(p);a=p[9]*(1+1/np.exp(p[0]))*L.P0/50.5788/np.sin(p[1]);p[3]=np.interp(M2,C.MSM,C.MSR)/a;T2=np.interp(M2,C.MSM,C.MST);p[4:7]=[np.log((np.exp(1.43878e7/z/C.T)-1)/(np.exp(1.43878e7/z/T2)-1)) for z in(510.,620.,775.)]
    F=L.model(p[:9])[0];R=[];A=[];PH=[];n=len(L.GA)
    for j,(x,y) in enumerate(L.GA):
        ph=((x-L.REF)/L.P0/(1+p[8])+L.PHR-p[7])%1;PH.append(ph);R.append(y+2.5*np.log10(np.interp(ph,L.pg,F[C.BM[j]])));z=np.ones(len(ph))
        A.append(np.c_[tuple(z*(j==k) for k in range(n))+tuple(z*(j==k)*(x-x.mean())/10 for k in range(3,n))+tuple(g(2*np.pi*m*ph) for m in(1,3) for g in(np.cos,np.sin))])
    r=np.concatenate(R);A=np.concatenate(A);w=np.concatenate([np.full(len(q),1/C.SC[j]) for j,q in enumerate(R)]);u=w.copy()
    for _ in range(9):c=np.linalg.lstsq(A*u[:,None],r*u,rcond=None)[0];d=(r-A@c)*w;u=w/np.sqrt(1+d*d/9)
    s=lambda q:(q+.25)%1-.25;sv=lambda f,q,v:np.savetxt(f,np.c_[q,v][np.argsort(q)],fmt='%.4f',delimiter=',',header='phase,dmag',comments='')
    k=L.pg;m=lambda b,q:-2.5*np.log10(np.interp(q%1,k,F[b])/F[b].max());sv(f'points_{tr}.csv',gr,m(2,gr))
    d=(r-A@c);i=0
    if tr=='ms':
        T=[];
        for j,q in enumerate(PH):
            e=d[i:i+len(q)];i+=len(q);o=m(C.BM[j],q)+e
            if j==2:sv('points_gaia.csv',s(q),o)
            if j>2:T.append((s(q)[::2],o[::2]))
        sv('points_tess.csv',np.concatenate([t[0] for t in T]),np.concatenate([t[1] for t in T]))
mod('ms');mod('compact')
