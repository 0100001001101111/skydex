"""How long do the dips last, and which star of the pair fits that? python3 length.py 862|98645. Own code; only the clock comes from the entry.
Each dip: 10-minute means within 1.5 days, star's variation = Gaussian process (Matern-3/2, numbers fitted to the light of the sector outside dips) + free line."""
import sys,glob,re,numpy as np
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from astropy.io import fits
S=sys.argv[1]
TIC,P,T0,LEN={'862':('200659405',22.5821,3183.2445,4.7),'98645':('233297754',70.9406,2928.992,7.5)}[S]
# mass and radius (Sun = 1) with errors: brighter star from the TESS Input Catalog as in the entry; companion from its Gaia G brightness at the distance of the pair (Mamajek's table)
def table():
    X=[l.split() for l in open('eem.txt')]; h=next(x for x in X if x and x[0]=='#SpT'); a=[]
    for x in X:
        if len(x)==len(h) and re.match(r'[FGKM]\d',x[0]):
            try: a.append((float(x[h.index('M_G')]),float(x[h.index('R_Rsun')]),float(x[h.index('Msun')])))
            except ValueError: pass
    return np.array(sorted(a))
TB=table(); G2,PLX={'862':(12.363,11.309),'98645':(11.504,11.185)}[S]; MG=G2+5*np.log10(PLX/100)
STAR={'brighter star':{'862':(.91,.05,.97,.08),'98645':(1.11,.06,.94,.08)}[S],'companion':(np.interp(MG,TB[:,0],TB[:,1]),.04*np.interp(MG,TB[:,0],TB[:,1]),np.interp(MG,TB[:,0],TB[:,2]),.05*np.interp(MG,TB[:,0],TB[:,2]))}
U=(.32,.25); K=.022
def shape(x,T,b,ex=1/6):
    v=2*np.sqrt((1+K)**2-b*b)/T; X=(x[:,None]+np.linspace(-.5,.5,7)*ex)*v; z=np.sqrt(X*X+b*b); mu=np.sqrt(np.clip(1-np.minimum(z,1-1e-9)**2,0,1)); return -((1-U[0]*(1-mu)-U[1]*(1-mu)**2)*np.clip((1+K-z)/(2*K),0,1)).mean(1)
def kern(d,p): a=np.sqrt(3)*d; return np.exp(2*p[0])*(1+a/np.exp(p[1]))*np.exp(-a/np.exp(p[1]))+np.exp(2*p[2])*(1+a/np.exp(p[3]))*np.exp(-a/np.exp(p[3]))
def load(f):
    d=fits.getdata(f,1); c=[x.upper() for x in d.columns.names]; t=np.array(d['TIME'],float); y=np.array(d['PDCSAP_FLUX' if 'PDCSAP_FLUX' in c else 'SAP_FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&np.isfinite(y)&((q&~(1<<14))==0 if 'PDCSAP_FLUX' in c else q==0); t,y=t[ok],y[ok]; y=(y/np.median(y)-1)*1e6
    cut=np.r_[0,np.flatnonzero(np.diff(t)>.4)+1,len(t)]; k=np.ones(len(t),bool)
    for a,b in zip(cut[:-1],cut[1:]): k[a:b]=(t[a:b]>t[a]+.2)&(t[a:b]<t[b-1]-.05)
    t,y=t[k],y[k]; dt=np.median(np.diff(t)); b=np.floor(t*144).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); T=np.bincount(i,t)/n; Y=np.array([np.median(y[i==j]) if n[j]>4 else y[i==j].mean() for j in range(len(u))]) if dt<.003 else np.bincount(i,y)/n; g=n>=.6*max(1,round(1/144/dt)); T,Y=T[g],Y[g]
    for _ in range(3): m=np.median([np.roll(Y,r) for r in(-3,-2,-1,1,2,3)],0); r=Y-m; k=np.abs(r)<4.5*1.4826*np.median(np.abs(r)); T,Y=T[k],Y[k]
    return T,Y
def phase(t): return (t-T0+P/2)%P-P/2
def hyper(T,Y):
    o=np.abs(phase(T))>.6*LEN/24; a,b=T[o],Y[o]; n=min(700,len(a)); B=[slice(i,i+n) for i in np.linspace(0,len(a)-n,3).astype(int)]; wn=1.4826*np.median(np.abs(np.diff(b)))/2**.5; s=b.std()
    def nl(p):
        if p.min()<-5 or not np.log(.01)<p[3]<p[1]<np.log(20): return 1e12
        o=0
        for k in B:
            C=kern(np.abs(a[k][:,None]-a[k][None]),p)+9*s*s; C[np.diag_indices_from(C)]+=np.exp(2*p[4])
            try: c,_=cho_factor(C,lower=True,check_finite=False)
            except Exception: return 1e12
            o+=np.log(np.diag(c)).sum()+.5*b[k]@cho_solve((c,_),b[k],check_finite=False)
        return o
    p0=np.array([np.log(s),np.log(2.),np.log(wn),np.log(.1),np.log(wn)]); return minimize(nl,p0,method='Nelder-Mead',options=dict(maxfev=220,initial_simplex=np.vstack([p0,p0+np.diag([.4,.4,-.5,.5,-.3])]))).x
def window(T,Y,p,tc):
    k=np.abs(T-tc)<1.5; t,y=T[k]-tc,Y[k]
    if len(t)<60: return None
    C=kern(np.abs(t[:,None]-t[None]),p)+1e8+1e8*np.outer(t,t); C[np.diag_indices_from(C)]+=np.exp(2*p[4]); return t*24,y-np.median(y),np.linalg.inv(C)
def sector(f):
    T,Y=load(f); p=hyper(T,Y); s=re.search(r's(\d{4})',f)[1]; W=[]
    for m in range(int(np.floor((T[0]-T0)/P)),int(np.ceil((T[-1]-T0)/P))+1):
        w=window(T,Y,p,T0+m*P)
        if w is None: continue
        n=(np.abs(w[0])<LEN/2).sum(); e=((np.abs(w[0])>LEN/2)&(w[0]<0)&(w[0]>-9)).sum(),((np.abs(w[0])>LEN/2)&(w[0]>0)&(w[0]<9)).sum()
        W.append((int(s),m,n/(LEN*6),e,w))
    # places without a dip, for planted ones
    F=[]; g=np.arange(T[0]+1,T[-1]-1,.5)
    for c in g:
        if abs(phase(c))<1.2: continue
        w=window(T,Y,p,c)
        if w is not None and (np.abs(w[0])<12).sum()>.93*144: F.append((int(s),c,w))
    return int(s),p,W,F
TT=np.r_[np.arange(2.4,12.01,.2)]; BB=np.array([0,.2,.35,.5,.6,.7,.78,.85,.9,.94]); TS=np.arange(-.8,.81,.2)
def sums(w):
    x,y,Ci=w; z=Ci@y; N=np.zeros((len(TT),len(BB),len(TS))); D=N.copy()
    for i,T in enumerate(TT):
        for j,b in enumerate(BB):
            Q=np.array([shape(x-s,T,b) for s in TS]); N[i,j]=Q@z; D[i,j]=np.einsum('ij,ij->i',Q@Ci,Q)
    return N,D
def lnL(L):     # common depth (not negative) and common shift; shift averaged
    N=sum(l[0] for l in L); D=sum(l[1] for l in L); g=.5*np.clip(N,0,None)**2/D-.5*np.log(D/D.max()); m=g.max(); return np.log(np.exp(g-m).mean(2))+m,N/D
def grid(l): return np.log(np.exp(l-l.max())@np.gradient(BB))+l.max()     # over impact, flat
def stat(l): g=grid(l); p=np.exp(g-g.max()); p/=p.sum(); c=np.cumsum(p); return [float(np.interp(q,c,TT)) for q in(.5,.16,.84,.025,.975)],float(TT[p.argmax()])
ECC=['circular','small (Rayleigh 0.05)','wide (half normal 0.32)','Kipping beta']
def draw(star,kind,rng,n):
    R,eR,M,eM=STAR[star]; r=rng.normal(R,eR,n).clip(.3); m=rng.normal(M,eM,n).clip(.2); e={0:np.zeros(n),1:rng.rayleigh(.05,n),2:np.abs(rng.normal(0,.32,n)),3:rng.beta(.867,3.03,n)}[kind].clip(0,.85); w=rng.uniform(0,2*np.pi,n); b=rng.uniform(0,.94,n); a=4.2083*P**(2/3)*(m/r**3)**(1/3); f=np.sqrt(1-e*e)/(1+e*np.sin(w)); T=24*P/np.pi*np.arcsin(np.clip(np.sqrt((1+K)**2-b*b)/a,0,1))*f; return T,b,(1+e*np.sin(w))/(1-e*e),e
def weigh(l,rng,n=60000):
    from scipy.interpolate import RegularGridInterpolator as I
    F=I((TT,BB),l-l.max(),bounds_error=False,fill_value=-60); o={}
    for k in range(4): o[k]={s:(lambda q:np.average(np.exp(F(np.c_[q[0],q[1]])),weights=q[2]))(draw(s,k,rng,n)) for s in STAR}
    return o
def job(a): return sums(a)
if __name__=='__main__':
    L=open('length_%s.txt'%S,'w'); rng=np.random.default_rng(2)
    def say(*x): print(*x,flush=True); print(*x,file=L)
    PO=Pool(9); R=sorted(PO.map(sector,sorted(glob.glob('tc/%s_*'%TIC)),chunksize=1),key=lambda r:r[0])
    for s,v in STAR.items(): say('%s: radius %.2f +- %.2f, mass %.2f +- %.2f, density %.2f (Sun = 1); longest dip on a round orbit %.2f h'%(s,*v,v[2]/v[0]**3,24*P/np.pi*(1+K)/(4.2083*P**(2/3)*(v[2]/v[0]**3)**(1/3))))
    W=[w for r in R for w in r[2]]
    for w in W: say('sector %d orbit %d: %.0f%% of the dip has data, points in the hours before/after %s'%(w[0],w[1],100*w[2],w[3]))
    use=[w for w in W if w[2]>.8 and min(w[3])>25]; Q=PO.map(job,[w[4] for w in use]); l,dep=lnL(Q); st,b=stat(l); i=np.unravel_index(l.argmax(),l.shape)
    say('used:',[(w[0],w[1]) for w in use]); say('length (first to last contact) %.1f h, 68%% %.1f to %.1f, 95%% %.1f to %.1f; best %.1f h; depth %.0f ppm; gain in ln L %.1f'%(*st,b,dep[i[0],i[1]].mean(),l.max())); np.savetxt('p_len_%s.csv'%S,np.c_[TT,(lambda g:100*np.exp(g-g.max()))(grid(l))],delimiter=',',header='x,y',comments='',fmt='%.3f')
    o=weigh(l,rng)
    for k in range(4): say('orbit %-24s: brighter star fits the length %.1f times as well as the companion'%(ECC[k],o[k]['brighter star']/o[k]['companion']))
    for j,w in enumerate(use): q=Q[:j]+Q[j+1:]; l2,_=lnL(q); s2,_b=stat(l2); o2=weigh(l2,rng,20000); say('  without sector %d: %.1f h (%.1f to %.1f); factor %.1f (round), %.1f (wide)'%(w[0],*s2[:3],o2[0]['brighter star']/o2[0]['companion'],o2[2]['brighter star']/o2[2]['companion']))
    np.savez('d/len_%s.npz'%S,l=l)
    tm=24*P/np.pi*(1+K)/(4.2083*P**(2/3)*(STAR['companion'][2]/STAR['companion'][0]**3)**(1/3)); say('the companion needs an orbit with eccentricity of at least '+', '.join('%.2f for %.1f h'%(max(0,((x/tm)**2-1)/((x/tm)**2+1)),x) for x in(st[3],st[1],st[0])))
    if S=='98645': old=STAR['brighter star']; STAR['brighter star']=(1.23,.13,.94,.08); o4=weigh(l,rng); STAR['brighter star']=old; say('with a radius of 1.23 +- 0.13 for the brighter star: factors '+', '.join('%.1f'%(o4[k]['brighter star']/o4[k]['companion']) for k in range(4)))
    # planted dips: same number, same sectors where possible, true star known
    dp=dep[i[0],i[1]].mean(); FF={r[0]:r[3] for r in R}; n=int(sys.argv[2]) if len(sys.argv)>2 else 60; res={}
    for s in STAR:
        T,b,wt,e=draw(s,0,rng,n); jobs=[]
        for a in range(n):
            for w in use:
                p=FF[w[0]] or sum(FF.values(),[]); c=p[rng.integers(len(p))][2]; jobs.append((c[0],c[1]+dp*shape(c[0],T[a],b[a]),c[2]))
        Z=PO.map(job,jobs,chunksize=4); B=[];H=[]
        for a in range(n): l3,_=lnL(Z[a*len(use):(a+1)*len(use)]); o3=weigh(l3,rng,8000); B.append([o3[k]['brighter star']/max(o3[k]['companion'],1e-30) for k in range(4)]); H.append(stat(l3)[0]+[T[a]])
        B,H=np.array(B),np.array(H); res[s]=B; say('planted, round orbits of the %s: true length inside the 68%% range %d of %d, middle error %+.2f h; factor for the brighter star (wide orbits): median %.2g, 16-84%% %.2g to %.2g; as high as the real one: %d of %d; (round) %d of %d'%(s,((H[:,1]<=H[:,5])&(H[:,5]<=H[:,2])).sum(),n,np.median(H[:,0]-H[:,5]),*np.percentile(B[:,2],[50,16,84]),(B[:,2]>=o[2]['brighter star']/o[2]['companion']).sum(),n,(B[:,0]>=o[0]['brighter star']/o[0]['companion']).sum(),n))
