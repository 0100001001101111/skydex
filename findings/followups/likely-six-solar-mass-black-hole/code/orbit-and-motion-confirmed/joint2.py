"""Host type from the moving spectra, then speed, mass function and companion light with positions and spectra together (pixel correlation 2.03 included)."""
from spd import *
from multiprocessing import Pool
from scipy.optimize import brentq
import os
O=np.load('orb.npy');S=load();t=np.array([s[0] for s in S]);CORR=2.03
meta={r['source_id']:r for fn in glob.glob('tl*.csv') if os.path.getsize(fn) for r in csv.DictReader(open(fn))}
ids=[f[3:-4] for f in sorted(glob.glob('tp/*.csv'))]
def raw(S,T,q,K,g):
    s=rvcurve(q,t);c=0
    for i,(_,w,f,e) in enumerate(S):
        m=np.interp(w/(1+(g+K*s[i])/Cc),*T);x=(w-858)/11;A=np.c_[m,m*x]/e[:,None];r=f/e-A@np.linalg.lstsq(A,f/e,rcond=None)[0];c+=r@r
    return c
def post(L,Q):
    M=np.array([grid(L/CORR,t,q) for q in Q]);return M
def one(f):
    T=tmpl(f'tp/{f}.csv');L,sc=like(S,T);Q=O[np.random.default_rng(2).integers(0,len(O),400)];M=post(L,Q)
    i,j=np.unravel_index(M.argmax(),M.shape);s=rvcurve(Q[i],t);gg=[]
    idx=np.arange(len(t))
    for g in G:
        v=np.clip((g+KG[j]*s+600)/10,0,len(V)-1.001);a=v.astype(int);h=v-a;gg.append((L[idx,a]*(1-h)+L[idx,a+1]*h).sum())
    g=G[int(np.argmax(gg))];c=raw(S,T,Q[i],KG[j],g);flat=sum(np.sum((f_/e-np.c_[np.ones(len(w)),(w-858)/11]/e[:,None]@np.linalg.lstsq(np.c_[np.ones(len(w)),(w-858)/11]/e[:,None],f_/e,rcond=None)[0])**2) for _,w,f_,e in S)
    return f,(flat-c)/.78/CORR,KG[j],g,M.max()-M[:,np.argmin(abs(KG))].mean()
def m2(F,m1):return brentq(lambda m:m**3/(m1+m)**2-F,1e-4,1e4)
if __name__=='__main__':
    with Pool(9) as p:R=p.map(one,ids)
    for r in sorted(R,key=lambda r:float(meta[r[0]]['teff'])):print('template T %.0f vb %.0f logg %.1f: gain over a line-free spectrum %.1f, K %+.0f systemic %+.0f, ln gain of motion %.1f'%(float(meta[r[0]]['teff']),float(meta[r[0]]['vbroad']),float(meta[r[0]]['logg']),*r[1:]))
    top=sorted(R,key=lambda r:-r[1])[:4];out=[]
    for r in top:
        L,_=like(S,tmpl(f'tp/{r[0]}.csv'));M=post(L,O[::2]);Q=O[::2];sg=np.sign(r[2]);k=KG*sg>=20
        # flat prior in K; weight of each (orbit, K)
        W=np.exp(M[:,k]-M[:,k].max());K=np.abs(KG[k]);rng=np.random.default_rng(0);n=rng.choice(W.size,4000,p=(W/W.sum()).ravel());a,b=np.unravel_index(n,W.shape);q=Q[a];Ks=K[b]+rng.uniform(-5,5,4000)
        F=1.0361e-7*Ks**3*q[:,0]*365.25*(1-q[:,1]**2)**1.5;pc=lambda x:np.percentile(x,[2.5,16,50,84,97.5]).round(2)
        ratio=q[:,4]/Ks;print('template',meta[r[0]]['teff'][:5],'K',pc(Ks),'e',pc(q[:,1]),'mass function from speeds',pc(F),'light-centre/host orbit',pc(ratio),'effective orbits',round(W.sum()**2/(W**2).sum()))
        for M1 in(.5,1.7,2.7):print('   host',M1,': companion from speeds alone (tilt 77 deg)',pc([m2(f/.92,M1) for f in F]))
