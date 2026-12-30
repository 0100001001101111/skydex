"""Orbit of the star from Gaia's single visits: all orbits the data allow (own sampler), and the mass of the unseen companion.
python post.py [first|last|half|loga|jit] : variants. Straight motion and parallax are solved exactly for every trial orbit."""
import sys,numpy as np,red,json
S='2147347308558810496'
def data(s=S): d,_=red.load(f'ep/{s}.csv'); return d
def xy(t,P,Tp,e):
    M=2*np.pi*((t[None]-Tp[:,None])/P[:,None]%1); E=M+e[:,None]*np.sin(M)
    for _ in range(12): E=E-(E-e[:,None]*np.sin(E)-M)/(1-e[:,None]*np.cos(E))
    return np.cos(E)-e[:,None],np.sqrt(1-e**2)[:,None]*np.sin(E)
def orb(d,q):      # q: logP(yr) e Tp a cosi om Om -> offset along the scan
    P=np.exp(q[:,0]); x,z=xy(d['t'],P,q[:,2],q[:,1]); a,ci,o,O=q[:,3],q[:,4],q[:,5],q[:,6]; co,so,cO,sO=np.cos(o),np.sin(o),np.cos(O),np.sin(O)
    A,B,F,G=a*(co*cO-so*sO*ci),a*(co*sO+so*cO*ci),a*(-so*cO-co*sO*ci),a*(-so*sO+co*cO*ci); s,c=np.sin(d['psi']),np.cos(d['psi'])
    return c*(A[:,None]*x+F[:,None]*z)+s*(B[:,None]*x+G[:,None]*z)
class Fit:
    def __init__(f,d,jit=.054,loga=False):
        f.d=d; f.loga=loga; w=1/(d['s']**2+jit**2); s,c=np.sin(d['psi']),np.cos(d['psi']); X=np.c_[s,c,d['f'],s*d['t'],c*d['t'],s*d['t']**2,c*d['t']**2]; I=np.linalg.inv(X.T@(X*w[:,None])); f.H=I@(X*w[:,None]).T; f.I=I; f.X=X; f.w=w; f.Q=np.diag(w)-(X*w[:,None])@f.H; f.L=np.linalg.cholesky(f.Q+1e-9*np.eye(len(w))).T
    def lp(f,q):
        ok=(q[:,0]>np.log(.5))&(q[:,0]<np.log(60))&(q[:,1]>0)&(q[:,1]<.97)&(q[:,3]>0)&(q[:,3]<80)&(abs(q[:,4])<1); l=np.full(len(q),-1e30)
        if ok.any(): r=f.d['y'][None]-orb(f.d,q[ok]); l[ok]=-.5*((r@f.L.T)**2).sum(1)-(np.log(q[ok,3]) if f.loga else 0)
        l[ok]-=0; return np.where(np.isfinite(l),l,-1e30)
    def run(f,q0,n=6000,W=80,seed=1):
        rng=np.random.default_rng(seed); q=q0+rng.normal(size=(W,7))*np.array([.03,.02,.02,.1,.03,.05,.05]); q[:,4]=np.clip(q[:,4],-.99,.99); l=f.lp(q); C=[]
        for i in range(n):
            a,b=rng.integers(0,W,(2,W)); g=np.where(rng.random(W)<.1,1.,.6*rng.uniform(.4,1.2,W)); p=q+g[:,None]*(q[a]-q[b])+rng.normal(size=q.shape)*1e-4; m=f.lp(p); k=np.log(rng.random(W))<m-l; q=np.where(k[:,None],p,q); l=np.where(k,m,l)
            if i>n//3 and i%10==0: C.append(np.c_[q,l])
        return np.concatenate(C)
    def plx(f,q,rng): r=f.d['y'][None]-orb(f.d,q); p=r@f.H.T; return p[:,2]+rng.normal(size=len(q))*f.I[2,2]**.5
def gaia0(): i,o,O=np.radians([39.047,76.833,127.738]); return np.array([np.log(1959.36/365.25),.606,-247.77/365.25,3.96,np.cos(i),o,O])
def m2(f,m1):
    m=np.ones_like(f)
    for _ in range(200): m=(f*(m1+m)**2)**(1/3)
    return m
def pct(v,n=2): return ' '.join(f'%.{n}f'%x for x in np.percentile(v,[2.5,16,50,84,97.5]))
def report(n,C,F,seed=0):
    rng=np.random.default_rng(seed); q=C[rng.integers(0,len(C),20000)]; P,a=np.exp(q[:,0]),q[:,3]; w=F.plx(q,rng); f=(a/w)**3/P**2; fc=(a/(w+.054))**3/P**2; m1=rng.normal(.64,.04,len(q))
    print(n,'visits',len(F.d['y']),'best chi2 %.1f'%(-2*C[:,7].max()),'\n  P days',pct(P*365.25,0),'\n  e',pct(q[:,1],3),'\n  a mas',pct(a),'\n  parallax',pct(w,3),'\n  mass function',pct(f),'\n  companion, Gaia parallax',pct(m2(f,m1)),'\n  companion, corrected   ',pct(m2(fc,m1)),'\n  share of heavier than 1.38 (corrected) %.2f'%(m2(fc,m1)>1.38).mean(),flush=True); return m2(fc,m1)
if __name__=='__main__':
    v=sys.argv[1] if len(sys.argv)>1 else 'all'; d=data(); k=np.ones(len(d['t']),bool)
    if v=='early': k=d['t']<np.percentile(d['t'],80)
    if v=='late': k=d['t']>np.percentile(d['t'],20)
    if v=='even': k=np.arange(len(k))%2==0
    if v=='odd': k=np.arange(len(k))%2==1
    d={x:y[k] for x,y in d.items()}; F=Fit(d,jit=.15 if v=='jit' else .054,loga=v=='loga'); C=F.run(gaia0()); a,b=C[:len(C)//2,0],C[len(C)//2:,0]; report(v,C,F); print('  halves of the chain: logP %.4f %.4f +- %.4f'%(a.mean(),b.mean(),C[:,0].std()))
    if v=='all': np.save('chain.npy',C)
