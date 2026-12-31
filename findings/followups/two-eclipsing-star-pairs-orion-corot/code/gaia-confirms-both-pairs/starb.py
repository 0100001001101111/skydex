"""Star B: the wave of 0.797 days and the eclipses in CoRoT, TESS and Gaia (python3 starb.py)"""
import csv,numpy as np
from scipy.optimize import minimize
P,T0=7.058593,2460498.889; F0=1.25476; rng=np.random.default_rng(5); L=open('starb.txt','w')
def say(*x): print(*x); print(*x,file=L)
def ph(t,T=T0): return ((t-T)/P+.25)%1-.25
def lc(z): q=np.load('d/lc_B_%s.npz'%z); return q['t'],q['y']
def dip(p,c,w,g): x=np.abs(p-c); return -np.clip((w+g/2-x)/g,0,1)     # flat bottom half length w-g/2, slopes g
def waves(t,f,n=2): a=2*np.pi*f*(t-2458000); return np.stack([np.ones(len(t))]+[h(k*a) for k in range(1,n+1) for h in(np.cos,np.sin)],1)
R=[r for r in csv.DictReader(open('d/ep_3319100389334765056.csv')) if r['g_mag']]; tg=np.array([float(r['g_obs_time']) for r in R])+2455197.5; fg=np.array([float(r['g_flux']) for r in R]); eg=1/np.array([float(r['g_flux_over_error']) for r in R]); fg/=np.median(fg)
# 1. the wave in each data set, frequency free
S={'CoRoT 2010':lc('C'),'TESS 2018/19':lc('T6'),'TESS 2020/21':lc('T33'),'TESS 2024/25':lc('T87'),'Gaia (Star B alone)':(tg,fg-1)}; W={}
def outside(t): p=ph(t); return (np.abs(p)>.025)&(np.abs(p-.531)>.03)
for n,(t,y) in S.items():
    k=outside(t); F=np.arange(1.1,1.4,2e-5 if 'Gaia' in n else 5e-4); r=[]
    for f in F: A=waves(t[k],f,1); c=np.linalg.lstsq(A,y[k],rcond=None)[0]; r.append(((y[k]-A@c)**2).sum())
    f=F[np.argmin(r)]; A=waves(t[k],f,1); c=np.linalg.lstsq(A,y[k],rcond=None)[0]; s=y[k].std(); s1=(y[k]-A@c).std(); W[n]=np.hypot(*c[1:3]); say('%-20s %d points, best frequency %.4f per day (%.4f d), swing +-%.2f%%, scatter %.3f%% -> %.3f%%'%(n,k.sum(),f,1/f,100*W[n],100*s,100*s1))
# 2. shape of the eclipses in CoRoT and TESS after the wave is taken out
def fit(t,y,f):
    p=ph(t); k=(np.abs(p)<.12)|(np.abs(p-.531)<.12); 
    def mod(q,full=False):
        A=np.c_[waves(t,f),dip(p,q[0],abs(q[2]),abs(q[3])+1e-4),dip(p,q[1],abs(q[4]),abs(q[5])+1e-4)]; c,_,_,_=np.linalg.lstsq(A,y,rcond=None); r=y-A@c; return (c,r,A) if full else (r**2).sum()
    b=min((minimize(mod,[c1,c2,w,.006,w,.006],method='Nelder-Mead',options=dict(maxfev=500,xatol=1e-5)) for c1 in(-.003,.0) for c2 in(.527,.533) for w in(.008,.012)),key=lambda r:r.fun).x; c,r,A=mod(b,True); return b,c,r,A
SH={}
for n,k in(('CoRoT 2010',['C']),('TESS 2018 to 2025',['T6','T33','T87'])):
    t=np.concatenate([lc(z)[0] for z in k]); y=np.concatenate([lc(z)[1] for z in k]); f=1.25476; b,c,r,A=fit(t,y,f); B=[]
    m=np.floor((t-T0)/P*2).astype(int); u=np.unique(m)      # errors: draw whole half orbits again
    for _ in range(40):
        j=np.concatenate([np.flatnonzero(m==x) for x in rng.choice(u,len(u))]); q=minimize(lambda q:(lambda A:((y[j]-A@np.linalg.lstsq(A,y[j],rcond=None)[0])**2).sum())(np.c_[waves(t[j],f),dip(ph(t[j]),q[0],b[2],abs(b[3])+1e-4),dip(ph(t[j]),q[1],b[4],abs(b[5])+1e-4)]),b[:2],method='Nelder-Mead',options=dict(maxfev=80,initial_simplex=[b[:2],b[:2]+[.003,0],b[:2]+[0,.003]])).x
        A2=np.c_[waves(t[j],f),dip(ph(t[j]),q[0],b[2],abs(b[3])+1e-4),dip(ph(t[j]),q[1],b[4],abs(b[5])+1e-4)]; c2=np.linalg.lstsq(A2,y[j],rcond=None)[0]; B.append([q[0],q[1],q[1]-q[0],c2[5],c2[6]])
    e=np.std(B,0); SH[n]=(b,c,e); say('%s: main eclipse at phase %.4f +- %.4f, full length %.1f h, depth %.3f +- %.3f%%; second at %.4f +- %.4f, %.1f h, %.3f +- %.3f%%; distance %.4f +- %.4f of the orbit'%(n,b[0],e[0],(2*b[2]+abs(b[3]))*P*24,100*c[5],100*e[3],b[1],e[1],(2*b[4]+abs(b[5]))*P*24,100*c[6],100*e[4],b[1]-b[0],e[2]))
c=SH['CoRoT 2010'][1]; sw=np.hypot(c[1],c[2]); say('share of Star B in the CoRoT light from the wave (CoRoT swing / Gaia swing): %.1f%%; so the eclipses take %.1f%% and %.1f%% of its own light'%(100*sw/W['Gaia (Star B alone)'],100*c[5]/(sw/W['Gaia (Star B alone)']),100*c[6]/(sw/W['Gaia (Star B alone)'])))
# 3. Gaia alone: wave + eclipses with the clock and shape of CoRoT
b=SH['CoRoT 2010'][0]; bt=SH['TESS 2018 to 2025'][0]; cen=[(b[0]+bt[0])/2,(b[1]+bt[1])/2]
def gaia(T,f=1.254757,js=.009,full=False,skip=None):
    p=ph(tg,T); A=np.c_[waves(tg,f),dip(p,cen[0],b[2],abs(b[3])+1e-4),dip(p,cen[1],b[4],abs(b[5])+1e-4)]; w=1/np.hypot(eg,js); k=np.ones(len(tg),bool); r0=0
    if skip is not None: k[skip]=False
    N=waves(tg,f); c0=np.linalg.lstsq(N[k]*w[k,None],(fg*w)[k],rcond=None)[0]; use=(A[:,5:]<-.02).sum(0)
    C=np.linalg.pinv(A[k]*w[k,None]); c=C@(fg*w)[k]; e=np.sqrt((C@C.T).diagonal()); g=.5*((((fg-N@c0)*w)[k]**2).sum()-(((fg-A@c)*w)[k]**2).sum()); return (g,c,e,use,A,p) if full else (g,c[5],c[6],use)
F=np.arange(1.2545,1.2551,1e-6); f=F[np.argmin([(lambda A:(((fg-A@np.linalg.lstsq(A,fg,rcond=None)[0]))**2).sum())(np.c_[waves(tg,x),dip(ph(tg),cen[0],b[2],abs(b[3])+1e-4),dip(ph(tg),cen[1],b[4],abs(b[5])+1e-4)]) for x in F])]
g,c,e,use,A,p=gaia(T0,f,full=True); r=fg-A@c; say('\nGaia, wave at %.6f per day (%.6f d): main eclipse %.1f +- %.1f%% (%d visits), second %.1f +- %.1f%% (%d visits); gain in ln L %.1f; scatter left %.2f%%'%(f,1/f,100*c[5],100*e[5],use[0],100*c[6],100*e[6],use[1],g,100*r.std()))
Z=[]
while len(Z)<4000:
    x=gaia(T0+rng.uniform(.3,P-.3),f)
    if min(x[3])>=2: Z.append((x[0] if x[1]>0 and x[2]>0 else 0,x[1],x[2]))
Z=np.array(Z); say('4000 other start moments with at least 2 visits in both windows: gain with two dips as high as the real one in %d; highest %.1f'%((Z[:,0]>=g).sum(),Z[:,0].max()))
clean=fg-waves(tg,f)@c[:5]
for i in np.argsort(p):
    if A[i,5]<-.02 or A[i,6]<-.02: say('   phase %.4f: %+.1f%% (expected %+.1f%%)'%(p[i],100*clean[i],100*(A[i,5]*c[5]+A[i,6]*c[6])))
np.savetxt('p_gaia_b.csv',np.c_[p,100*clean],delimiter=',',header='x,y',comments='',fmt='%.4f'); t,y=lc('C'); bb,cc,rr,AA=fit(t,y,1.25476); y=y-waves(t,1.25476)@cc[:5]; q=ph(t); E=np.arange(-.25,.7501,.008); i=np.digitize(q,E); sh=sw/W['Gaia (Star B alone)']; np.savetxt('p_corot_b.csv',np.array([[q[i==k].mean(),100*np.mean(y[i==k])/sh] for k in range(1,len(E)) if (i==k).sum()>20]),delimiter=',',header='x,y',comments='',fmt='%.4f')
d=(b[1]-b[0]-.5); say('\ne cos w = %.4f from CoRoT, %.4f from TESS'%(np.pi/2*d,np.pi/2*(bt[1]-bt[0]-.5)))
