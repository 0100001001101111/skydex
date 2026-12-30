"""weigh.py <dark|one|two> [variant]: masses of both stars from the speed swing, the Gaia brightness (G, BP, RP), the waves in ZTF g and r, and the size of the giant from its distance.
dark: black hole, no light. one: a single normal star. two: a close pair of equal normal stars."""
import sys,time,numpy as np
from waves import gaia,ztf,fit,rob,off,S
from model import curve
mode=sys.argv[1]; var=sys.argv[2] if len(sys.argv)>2 else 'base'; NC={'dark':0,'one':1,'two':2}[mode]; SCALE=RAD=1.   # light of the companion against that of normal stars
P=52.068; LAM=dict(bp=.615,g=.73,rp=.80,zg=.49,zr=.64); T1={'cool':4000.,'hot':4700.}.get(var,4350.)   # wavelengths after the dust, micron
L=gaia('ep/EPOCH_PHOTOMETRY.'+S); t,m,_=L['g']; w=2*np.pi*t/P; p=rob(np.c_[np.cos(2*w),np.sin(2*w),np.cos(w),np.sin(w),np.ones(len(t))],m)[0]; T0=np.arctan2(p[1],p[0])/4/np.pi*P
if abs(((T0-6.83)/P+.5)%1-.5)>.2: T0+=P/2     # the minimum after which the giant moves towards us (joint.py): companion in front
ZL=ztf('zt/target.csv'); Z=fit(ztf('zt/target.csv'),52.068); ZA={b:(Z[b][0],max(Z[b][1],.003)) for b in('zg','zr')}
if var=='loose': ZA={b:(v[0],.009) for b,v in ZA.items()}   # waves in ZTF trusted to 0.009 mag only
if var=='nog': ZA={b:(v[0],9.) for b,v in ZA.items()}      # ZTF not used
MSM=[.5,.7,.88,1.,1.13,1.25,1.38,1.5,1.61,1.75,1.88,2.05,2.3,2.75,3.4,4.,4.7,5.5,7.];MSR=[.5,.7,.85,1.01,1.17,1.36,1.47,1.62,1.73,1.79,1.86,2.0,2.2,2.5,2.9,3.1,3.4,3.7,4.2];MST=[3750,4450,5270,5770,6050,6350,6640,7000,7220,7800,8080,8840,9700,10700,12500,14000,15700,17000,20000]
bb=lambda l,T:1/(np.exp(14388/(l*T))-1)
yb={b:.08*(14388/(l*T1))/(1-np.exp(-14388/(l*T1)))*(1.35 if var=='gd' else 1) for b,l in LAM.items()}; ub={'bp':.80,'g':.72,'rp':.65,'zg':.95,'zr':.78}
if var=='ld': ub={k:v-.15 for k,v in ub.items()}
R0,sR={'far':(31.,5.),'cool':(30.,5.),'hot':(24.,4.)}.get(var,(27.,4.5)); K0,eK=78.2,3.5
ZD={}
for b,(t,m,f) in ZL.items():   # full ZTF curves: each field and year on its own zero point, phase shift free (last parameter)
    G=off((t,m,f*100+np.floor(t/365.25))); G=G[:,G.sum(0)>7]; k=G.sum(1)>0; t,m,G=t[k],m[k],G[k]; w=2*np.pi*t/P; _,sc,_,_=rob(np.c_[np.array([h(j*w) for j in(1,2,3,4) for h in(np.cos,np.sin)]).T,G],m); ZD[b]=(t,m,G,sc)
FULL=var.startswith('full'); FL=.004
if var=='fullcool': T1=4000.; R0,sR=30.,5.
if var=='fullhot': T1=4700.; R0,sR=24.,4.
ph0=np.unique(np.r_[np.linspace(0,.11,14),np.linspace(.11,.39,12),np.linspace(.39,.5,14)]); pg=np.r_[ph0,1-ph0[-2::-1]]; s0={'g':.0066,'bp':.0185,'rp':.0077}; gg=np.linspace(0,1,400,endpoint=False)
def phys(p):
    q,ci,fill,K,dt=np.exp(p[0]),p[1],p[2],p[3],p[4]; si=np.sqrt(1-ci*ci); a=K*(1+1/q)*P/50.5788/si; M=a**3/(P/365.25)**2/215.032**3; return q,ci,fill,K,dt,si,a,M/(1+q),M*q/(1+q)
def bands(p,B):
    q,ci,fill,K,dt,si,a,M1,M2=phys(p)
    if NC: m=M2/NC; R2,T2=np.interp(m,MSM,MSR)*np.sqrt(NC),np.interp(m,MSM,MST); R2=R2*RAD; r2=max(R2/a,.0101); sb=[SCALE*bb(LAM[b],T2)/bb(LAM[b],T1)*(R2/a/r2)**2 for b in B]
    else: r2,sb=.0101,[1e-9]*3
    F,l,rv=curve(ph0,q,np.arccos(ci),fill,r2,sb,[ub[b] for b in B],(.5,.45,.4),[yb[b] for b in B]); return F,l,rv,a
LO=np.array([np.log(.3),0,.4,50,-.03,-.03]); HI=np.array([np.log(30),.95,.999,110,.03,.03])
def lp(p,full=False):
    if np.any(p<LO)|np.any(p>HI): return -np.inf,None
    q,ci,fill,K,dt,si,a,M1,M2=phys(p)
    if not .15<M1<8 or M2>30 or (NC and M2/NC>7): return -np.inf,None
    F,l,rv,a=bands(p,('bp','g','rp')); H,lz,_,_=bands(p,('zg','zr','zr')); c=0; O={}
    for j,b in enumerate(('bp','g','rp')):
        t,m,_=L[b]; ph=((t-T0)/P+.5+p[4])%1; r=m+2.5*np.log10(np.interp(ph,pg,np.r_[F[j],F[j][-2::-1]])); s=np.hypot(s0[b],.003); r-=np.median(r); r-=np.mean(np.clip(r,-3*s,3*s)); k=9*np.log1p((r/s)**2/9); c+=k.sum(); O[b]=k.sum()
    for j,b in enumerate(('zg','zr')):
        A=2*np.mean(np.interp(gg,pg,-2.5*np.log10(np.r_[H[j],H[j][-2::-1]]))*np.cos(4*np.pi*gg)); 
        O[b]=A
        if not FULL: c+=((A-ZA[b][0])/ZA[b][1])**2; continue
        t,m,G,sc=ZD[b]; ph=((t-T0)/P+.5+p[5])%1; r=m+2.5*np.log10(np.interp(ph,pg,np.r_[H[j],H[j][-2::-1]])); u=np.ones(len(t))
        for _ in range(3): co=((G*u[:,None]*r[:,None]).sum(0)/(G*u[:,None]).sum(0)); d=(r-G@co)/sc; u=1/(1+d*d/9)
        k=9*np.log1p(d*d/9); c+=k.sum(); O[b]=k.sum()
    R1=a*rv; c+=((R1-R0*np.sqrt(1-l[1]))/sR)**2+((K-K0)/eK)**2+(dt/.004)**2+(p[5]/.012)**2; return -c/2,(M1,M2,R1,l[0],l[1],l[2],lz[0],np.degrees(np.arccos(ci)),O['bp'],O['g'],O['rp'],O['zg'],O['zr'])
if __name__=='__main__':
    rng=np.random.default_rng(2); S0=[]; n=16; t0=time.time()
    while len(S0)<160:
        p=np.r_[rng.uniform(0,2.3),rng.uniform(.02,.8),rng.uniform(.6,.97),rng.normal(K0,eK),rng.normal(0,.002),rng.normal(.0,.005)]; v,b=lp(p)
        if np.isfinite(v): S0.append((v,tuple(p),b))
    S0.sort(key=lambda s:-s[0]); X=np.array([s[1] for s in S0[:n]]); V=np.array([s[0] for s in S0[:n]]); B=[s[2] for s in S0[:n]]; C=[];acc=0;k=0
    while time.time()-t0<85:   # differential evolution chains
        k+=1; g=1. if k%10==0 else 2.38/np.sqrt(10)*rng.uniform(.4,1.1)
        for i in range(n):
            a,b=rng.choice([j for j in range(n) if j!=i],2,replace=False); q=X[i]+g*(X[a]-X[b])+rng.normal(size=6)*np.array([.01,.004,.002,.1,1e-4,1e-4]); v,o=lp(q)
            if np.log(rng.uniform())<v-V[i]: X[i],V[i],B[i]=q,v,o;acc+=1
            C.append(np.r_[X[i],V[i],B[i]])
    C=np.array(C); C=C[len(C)*2//5:]; i=C[:,6].argmax(); f=lambda j:'%.2f [%.2f, %.2f]'%tuple(np.percentile(C[:,j],[50,2.5,97.5])); h=np.array_split(C[:,8],2)
    print(mode,var,'steps',k,'accept %.2f'%(acc/k/n),'halves M2 %.2f %.2f'%tuple(np.median(x) for x in h),'| best chi2 %.1f'%(-2*C[i,6]),'\n   giant M',f(7),'R',f(9),'| companion M',f(8),'| tilt',f(14),'| fill',f(2),'\n   share BP',f(10),'RP',f(12),'g',f(13),'| best: M1 %.2f M2 %.2f'%(C[i,7],C[i,8]),'chi2 BP %.1f G %.1f RP %.1f waves g %.3f r %.3f'%tuple(C[i,15:]),'| measured g %.3f+-%.3f r %.3f+-%.3f'%(*ZA['zg'],*ZA['zr']),flush=True)
    np.save(f'w_{mode}_{var}.npy',C[::10])
