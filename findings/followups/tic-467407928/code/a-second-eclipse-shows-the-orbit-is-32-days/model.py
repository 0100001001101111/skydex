"""Both eclipses of TIC 467407928 with one orbit: two round stars, free sizes, tilt, shape of the orbit, surface brightness and foreign light."""
import glob,numpy as np,sys
from multiprocessing import Pool
from scipy.optimize import least_squares
from tess import light,P,T0
D=[]
for f in sorted(glob.glob('d/tc_467_*/*.fits')):
    s=int(f.split('_')[2].split('/')[0]); T,L,bg=light(f)
    if np.median(L)<1000: continue
    for k,off in ((0,0),(1,15.82)):
        for n in np.arange(np.floor((T[0]-T0-off)/P),np.ceil((T[-1]-T0-off)/P)+1):
            c=T0+off+n*P; q=(T-c)*24; o=(np.abs(q)>(5 if k==0 else 9.5))&(np.abs(q)<22); u=np.abs(q)<22
            if (o&(q<0)).sum()<8 or (o&(q>0)).sum()<8 or (np.abs(q)<7).sum()<24: continue
            p=np.polyfit(q[o],L[o],1); z=L/np.polyval(p,q); D.append((k,s,int(n),T[u]-T0-n*P,z[u],max(z[o].std(),3e-4)))
t=np.concatenate([d[3] for d in D]); y=np.concatenate([d[4] for d in D]); e=np.concatenate([np.full(len(d[3]),d[5]) for d in D]); cyc=np.concatenate([np.full(len(d[3]),d[2]) for d in D]); kk=np.concatenate([np.full(len(d[3]),d[0]) for d in D])
GT=np.array([(float(a),float(b)) for a,b in __import__('gaiadat').G])   # time after eclipse (d), G loss
rr=(np.arange(24)+.5)/24
def lost(z,ra,rb,u):   # share of star a (limb darkening u) hidden by star b at distance z
    o=np.zeros(len(z)); n=0; r=rr*ra
    w=rr*(1-u*(1-np.sqrt(1-rr**2))); w/=w.sum(); zz=z[:,None]; c=(zz**2+r**2-rb**2)/(2*np.maximum(zz,1e-9)*r); return (np.arccos(np.clip(c,-1,1))/np.pi*w).sum(1)
def orb(tt,ec,es,ci):
    ex=np.hypot(ec,es); w=np.arctan2(es,ec); f0=np.pi/2-w; E0=2*np.arctan2(np.sqrt(1-ex)*np.sin(f0/2),np.sqrt(1+ex)*np.cos(f0/2)); M=2*np.pi*tt/P+E0-ex*np.sin(E0); M=(M+np.pi)%(2*np.pi)-np.pi; E=M+ex*np.sin(M)
    for _ in range(30): E=E-(E-ex*np.sin(E)-M)/(1-ex*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+ex)*np.sin(E/2),np.sqrt(1-ex)*np.cos(E/2)); r=1-ex*np.cos(E); s=np.sin(f+w); return r*np.sqrt(np.clip(1-s*s*(1-ci*ci),0,None)),s>0
def flux(tt,p,u=(.35,.45),third=None):
    dt,s,k,ci,ec,es,J,l3=p; r1=s/(1+k); r2=s-r1; z,fr=orb(tt-dt,ec,es,ci); L2=J*k*k*(1-u[1]/3)/(1-u[0]/3); a=lost(z,r1,r2,u[0])*fr; b=lost(z,r2,r1,u[1])*(~fr); return 1-(a+L2*b)/(1+L2)*(1-(l3 if third is None else third))
ex=np.array([-.0104,0,.0104])
def res(p):
    m=np.mean([flux(t+x,p) for x in ex],0); g=(1-flux(GT[:,0],p,third=0)-GT[:,1])/.012; return np.r_[(y-m)/(e*1.3+.0006),g]
lo=[-.02,.02,.15,0,-.1,-.7,.001,0]; hi=[.02,.35,6,.3,.1,.7,3,.7]
def go(seed):
    g=np.random.default_rng(seed); p0=[0,g.uniform(.05,.15),np.exp(g.uniform(-1.2,1.3)),g.uniform(.0,.1),-.02,g.uniform(-.5,.5),np.exp(g.uniform(-3.5,0)),.4]
    try: o=least_squares(res,p0,bounds=(lo,hi),x_scale=[.005,.02,.2,.02,.01,.1,.1,.1],loss='soft_l1',max_nfev=70)
    except Exception: return None
    return 2*o.cost,o.x
if __name__=='__main__':
    print('eclipses',[(d[0],d[1],d[2]) for d in D],'points',len(t))
    with Pool(9) as p: R=[r for r in p.map(go,range(72),chunksize=2) if r]
    R.sort(key=lambda r:r[0]); print('chi2, dt, (R1+R2)/a, R2/R1, cos i, e cos w, e sin w, J, foreign light')
    seen=[]
    for c,x in R:
        if any(np.abs(x[2]-q[2])<.03*q[2] and abs(x[5]-q[5])<.02 for q in seen): continue
        seen.append(x); print('%.0f'%c,x.round(4),'L2/L1 %.3f'%(x[6]*x[2]**2)); 
        if len(seen)>12: break
