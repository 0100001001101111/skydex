"""joint.py: orbit of each giant from Gaia's single visits. sky = positions only, speed = velocities only, both = one orbit for both, with the light share of the companion left free."""
import csv,sys,numpy as np,pandas as pd,red
from multiprocessing import Pool
G=pd.read_csv('gs.csv').set_index('source_id'); O=pd.read_csv('nss.csv').set_index('source_id'); C=pd.read_csv('src/catalog.csv').set_index('source_id'); AU=1.495979e8
def rv(s):
    R=[r for r in csv.DictReader(open(f'ep/EPOCH_PARAMETERS_RVS_SINGLE.{s}.csv')) if r['radial_velocity'] and r['rv_validity_flag']=='true' and float(r['rv_outlier_probability'] or 0)<.5]; t,v,e=[np.array([float(r[k]) for r in R]) for k in('obs_time_rv','radial_velocity','radial_velocity_error')]; return dict(t=(t-1802.5-936.875)/365.25,v=v,s=e)
def kep(t,q):
    P,e=np.exp(q[:,0]),q[:,1]; M=2*np.pi*((t[None]-q[:,2,None])/P[:,None]%1); E=M+e[:,None]*np.sin(M)
    for _ in range(12): E=E-(E-e[:,None]*np.sin(E)-M)/(1-e[:,None]*np.cos(E))
    return np.cos(E)-e[:,None],np.sqrt(1-e**2)[:,None]*np.sin(E),E
class Fit:   # q: logP e Tp a cosi om Om K jit_sky jit_v
    def __init__(f,s,mode):
        f.m=mode; d,_=red.load(f'ep/EPOCH_ASTROMETRY.{s}.csv'); f.d=d; f.r=rv(s); S,c=np.sin(d['psi']),np.cos(d['psi']); f.X=np.c_[S,c,d['f'],S*d['t'],c*d['t']]
    def sky(f,q):
        d=f.d; x,z,_=kep(d['t'],q); a,ci,o,O_=q[:,3],q[:,4],q[:,5],q[:,6]; co,so,cO,sO=np.cos(o),np.sin(o),np.cos(O_),np.sin(O_)
        A,B,F,H=a*(co*cO-so*sO*ci),a*(co*sO+so*cO*ci),a*(-so*cO-co*sO*ci),a*(-so*sO+co*cO*ci); return np.cos(d['psi'])*(A[:,None]*x+F[:,None]*z)+np.sin(d['psi'])*(B[:,None]*x+H[:,None]*z)
    def vel(f,q): x,z,_=kep(f.r['t'],q); n=np.hypot(x,z); c,s=x/n,z/n; o=q[:,5]; return q[:,7,None]*(c*np.cos(o)[:,None]-s*np.sin(o)[:,None]+(q[:,1]*np.cos(o))[:,None])
    def lin(f,y,X,w):   # best linear terms for every trial orbit; returns cost, terms, covariance
        N=np.einsum('ki,ij,il->kjl',w,X,X); b=np.einsum('ki,ij->kj',w*y,X); p=np.linalg.solve(N,b[...,None])[...,0]; return (w*y*y).sum(1)-(p*b).sum(1)+np.linalg.slogdet(N)[1],p,N
    def lp(f,q):
        ok=(q[:,0]>np.log(.3))&(q[:,0]<np.log(30))&(q[:,1]>=0)&(q[:,1]<.95)&(q[:,3]>0)&(abs(q[:,4])<1)&(q[:,7]>0)&(q[:,8]>0)&(q[:,8]<1)&(q[:,9]>0)&(q[:,9]<5); l=np.full(len(q),-1e30)
        if not ok.any(): return l
        Q=q[ok]; t=np.zeros(len(Q))-Q[:,8]/.05-Q[:,9]/.5
        if f.m!='speed': w=1/(f.d['s'][None]**2+Q[:,8,None]**2); t+=-.5*f.lin(f.d['y'][None]-f.sky(Q),f.X,w)[0]+.5*np.log(w).sum(1)
        if f.m!='sky': w=1/(f.r['s'][None]**2+Q[:,9,None]**2); t+=-.5*f.lin(f.r['v'][None]-f.vel(Q),np.ones((len(f.r['v']),1)),w)[0]+.5*np.log(w).sum(1)
        l[ok]=np.where(np.isfinite(t),t,-1e30); return l
    def plx(f,q,rng): w=1/(f.d['s'][None]**2+q[:,8,None]**2); _,p,N=f.lin(f.d['y'][None]-f.sky(q),f.X,w); return p[:,2]+rng.normal(size=len(q))*np.linalg.inv(N)[:,2,2]**.5
def q0(s): o=O.loc[s]; i,a,b=np.radians([o.inclination,o.arg_periastron,o.pos_ascending_node]); return np.array([np.log(o.period/365.25),o.eccentricity,o.t_periastron/365.25,o.semi_major_axis,np.cos(i),a,b,o.semi_amplitude_primary,.03,.2])
def run(F,q0,n=7000,W=60,seed=1):
    rng=np.random.default_rng(seed); q=q0+rng.normal(size=(W,10))*np.array([.002,.005,.005,.02,.005,.01,.01,.1,.005,.03]); q[:,8:]=abs(q[:,8:]); l=F.lp(q); S=[]
    for i in range(n):
        a,b=rng.integers(0,W,(2,W)); g=np.where(rng.random(W)<.1,1.,.53*rng.uniform(.3,1.2,W)); p=q+g[:,None]*(q[a]-q[b])+rng.normal(size=q.shape)*1e-5; m=F.lp(p); k=np.log(rng.random(W))<m-l; q=np.where(k[:,None],p,q); l=np.where(k,m,l)
        if i>n//3 and i%10==0: S.append(np.c_[q,l])
    return np.concatenate(S)
def solve(f,m1):
    m=np.ones_like(f)
    for _ in range(200): m=(f*(m1+m)**2)**(1/3)
    return m
pc=lambda v,n=3:' '.join(f'%.{n}f'%x for x in np.percentile(v,[2.5,16,50,84,97.5]))
def one(a):
    s,mode=a; F=Fit(s,mode); S=run(F,q0(s)); q=S[:,:10]; rng=np.random.default_rng(2); P,e,K=np.exp(q[:,0]),q[:,1],q[:,7]; o=[f"{C.tyc[s]} {mode}: visits {len(F.d['y'])} sky, {len(F.r['v'])} speed | P d {pc(P*365.25,1)} | e {pc(e)}"]
    if mode!='speed': w=F.plx(q,rng); o.append(f'   a mas {pc(q[:,3])} | incl {pc(np.degrees(np.arccos(q[:,4])),1)} | parallax {pc(w)} | extra scatter mas {pc(q[:,8])}')
    if mode!='sky': o.append(f'   K {pc(K,2)} | extra scatter km/s {pc(q[:,9],2)}')
    if mode=='both':
        si=np.sqrt(1-q[:,4]**2); a1=K*P*365.25*86400*np.sqrt(1-e*e)/2/np.pi/si/AU; f=a1**3/P**2; m1=np.clip(rng.normal(C.m1_msun[s],.14,len(q)),.7,None); m2=solve(f,m1); r=q[:,3]/(w-G.tentative_parallax_bias[s])/a1; B=m2/(m1+m2); b=B*(1-r); lr=b/(1-b); np.save(f'chain_{s}.npy',np.c_[q,w,m1,m2,lr,f]); o.append(f'   companion mass {pc(m2,2)} | light of companion / giant {pc(lr,4)} | without parallax correction {pc(B*(1-q[:,3]/w/a1),4)}'); o.append('   companion for a giant of '+', '.join('%.1f: %.2f'%(x,np.median(solve(f,x))) for x in(.9,1.1,1.3,1.5,1.8)))
    return '\n'.join(o)
if __name__=='__main__':
    with Pool(8) as p: print('\n'.join(p.imap(one,[(s,m) for s in C.index for m in('both','sky','speed')],chunksize=1)))
