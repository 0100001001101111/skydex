"""Both eclipses of TIC 270778428 with one orbit: two round stars. Foreign light is free in every TESS sector (same for both eclipses of that sector); Gaia sets the true depth."""
import glob,csv,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from tess import light,P,T0
OF=11.445; D=[]
for f in sorted(glob.glob('d/tc_270_*/*.fits')):
    s=int(f.split('_')[2].split('/')[0]); T,L,bg=light(f)
    for k,off,h0 in ((0,0,5.),(1,OF,8.5)):
        for n in np.arange(np.floor((T[0]-T0-off)/P),np.ceil((T[-1]-T0-off)/P)+1):
            q=(T-T0-off-n*P)*24; o=(np.abs(q)>h0)&(np.abs(q)<18); u=np.abs(q)<18
            if (o&(q<0)).sum()<8 or (o&(q>0)).sum()<8 or (np.abs(q)<h0).sum()<1.7*h0*2*.6: continue
            p=np.polyfit(q[o],L[o],1); z=np.polyval(p,q)-L; D.append((k,s,int(n),T[u]-T0-n*P,z[u],z[o].std()))
t=np.concatenate([d[3] for d in D]); y=np.concatenate([d[4] for d in D]); e=np.concatenate([np.full(len(d[3]),d[5]) for d in D]); sec=np.concatenate([np.full(len(d[3]),d[1]) for d in D]); kk=np.concatenate([np.full(len(d[3]),d[0]) for d in D]); S=np.unique(sec)
G=[]
for r in csv.DictReader(open('d/EPOCH_PHOTOMETRY_6072976936428998400.csv')):
    if r['g_flux'] and r['g_obs_time']: G.append((float(r['g_obs_time'])-1802.5,float(r['g_flux'])))
G=np.array(G); G=G[np.isfinite(G).all(1)]; G[:,1]=1-G[:,1]/np.median(G[:,1]); ph=(G[:,0]-T0+3)%P-3; i=(np.abs(ph)<.5)|(np.abs(ph-OF)<.5); GT=np.c_[ph[i],G[i,1]]
rr=(np.arange(24)+.5)/24
def lost(z,ra,rb,u):
    r=rr*ra; w=rr*(1-u*(1-np.sqrt(1-rr**2))); w/=w.sum(); zz=z[:,None]; return (np.arccos(np.clip((zz**2+r**2-rb**2)/(2*np.maximum(zz,1e-9)*r),-1,1))/np.pi*w).sum(1)
def orb(tt,ec,es,ci):
    ex=np.hypot(ec,es); w=np.arctan2(es,ec); f0=np.pi/2-w; E0=2*np.arctan2(np.sqrt(1-ex)*np.sin(f0/2),np.sqrt(1+ex)*np.cos(f0/2)); M=2*np.pi*tt/P+E0-ex*np.sin(E0); M=(M+np.pi)%(2*np.pi)-np.pi; E=M+ex*np.sin(M)
    for _ in range(25): E=E-(E-ex*np.sin(E)-M)/(1-ex*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+ex)*np.sin(E/2),np.sqrt(1-ex)*np.cos(E/2)); s=np.sin(f+w); return (1-ex*np.cos(E))*np.sqrt(np.clip(1-s*s*(1-ci*ci),0,None)),s>0
def loss(tt,p,u=(.5,.5)):   # share of the pair's light lost; star 1 is hidden at the short eclipse
    dt,s,k,ci,ec,es,J=p; r1=s/(1+k); r2=s-r1; z,fr=orb(tt-dt,ec,es,ci); L2=J*k*k*(1-u[1]/3)/(1-u[0]/3); return (lost(z,r1,r2,u[0])*fr+L2*lost(z,r2,r1,u[1])*(~fr))/(1+L2)
ex=np.array([-.0104,0,.0104])
def parts(p):
    m=np.mean([loss(t+x,p) for x in ex],0); c={}
    for s in S: i=sec==s; c[s]=(m[i]*y[i]/e[i]**2).sum()/max((m[i]**2/e[i]**2).sum(),1e-9)
    return m,c
def res(p):
    m,c=parts(p); a=np.array([c[s] for s in sec]); return np.r_[(y-a*m)/(e*1.3),(loss(GT[:,0],p)-GT[:,1])/.008]
lo=np.array([-.03,.02,.2,0,-.3,-.8,.02]); hi=np.array([.03,.35,5,.3,.2,.8,20]); sc=np.array([.005,.02,.2,.02,.01,.1,.1])
def fitk(a):   # size ratio held at k, several starts
    k,seed=a; g=np.random.default_rng(seed); p0=[0,g.uniform(.06,.12),g.uniform(.005,.06),-.078,g.uniform(.1,.45),np.exp(g.uniform(-1,1))]; f=[0,1,3,4,5,6]; full=lambda q:np.array([q[0],q[1],k,*q[2:]])
    try: o=least_squares(lambda q:res(full(q)),p0,bounds=(lo[f],hi[f]),x_scale=sc[f],loss='soft_l1',max_nfev=50)
    except Exception as x: return k,1e9,None
    return k,2*o.cost,full(o.x)
if __name__=='__main__':
    print('eclipses used (kind, sector, cycle)',[(d[0],d[1],d[2]) for d in D],'points',len(t),'Gaia points near eclipses',GT.round(3).tolist())
    K=[.4,.5,.6,.7,.8,.85,.9,.95,1,1.05,1.1,1.2,1.35,1.5,1.8,2.2,3]
    with Pool(9) as p: R=p.map(fitk,[(k,s) for k in K for s in range(5)],chunksize=1)
    a=4.2083*(P*P*2.7)**(1/3)
    for k in K:
        c,x=min(((r[1],r[2]) for r in R if r[0]==k),key=lambda q:q[0]); e0=np.hypot(x[4],x[5]); d=[100*loss(np.linspace(-.4,.4,801)+o,x).max() for o in (0,OF)]; r1=x[1]*a/(1+k)
        print('R2/R1 %.2f chi2 %.1f sum/a %.4f tilt %.2f e %.3f (cos %.4f sin %.4f) surface %.3f light %.2f true depth short %.1f%% long %.1f%% | 2.7 Suns in all: R %.2f %.2f'%(k,c,x[1],np.degrees(np.arcsin(x[3])),e0,x[4],x[5],x[6],x[6]*k*k,*d,r1,k*r1),list(x.round(5)))
