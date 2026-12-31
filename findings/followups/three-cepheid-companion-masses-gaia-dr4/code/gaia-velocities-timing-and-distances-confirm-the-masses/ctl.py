"""Controls: planted orbits; shift caused by pulsation if another star is in the image; wrong orbit clocks; finer timing."""
import csv,numpy as np
from multiprocessing import Pool
from stars import S
from pos import *
def flux(k,D):
    r=[(float(x['g_obs_time']),float(x['g_flux'])) for x in csv.DictReader(open(f"d/EPOCH_PHOTOMETRY_{S[k]['id']}.csv")) if x['g_obs_time'] and x['g_flux']];r=np.array(r);t=D[:,0]*365.25+2737.875-.375+.0
    t=D[:,0]*365.25+7.5*365.25;j=abs(r[:,0][None]-t[:,None]).argmin(1);d=abs(r[j,0]-t);f=r[j,1];f=np.where(d<.02,f,np.median(r[:,1]));return np.median(f)/f-1,(d<.02).sum()
def plant(a):
    k,seed,inc=a;s=S[k];r=np.random.default_rng(seed);D=prep(k).copy();n=noise(D,s);t=D[:,0]*365.25+57936.875;C,A,I,O,_,_=scan(D,s,n,I=np.arange(5,180,5.),O=np.arange(0,360,10.));size=summ(C,A,I,O)[2]
    w=np.radians(s['w']);X,Y=kepXY(t,s['P'],s['T0'],s['e']);o=r.uniform(0,2*np.pi);ci=np.cos(np.radians(inc));cO,sO,cw,sw=np.cos(o),np.sin(o),np.cos(w),np.sin(w)
    east=(cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y;north=(cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y
    D[:,3]=size*(east*np.sin(D[:,1])+north*np.cos(D[:,1]))+.4*D[:,2]+r.normal(size=len(D))*np.hypot(D[:,4],n);x=summ(*scan(D,s,n,I=np.arange(2.,180,2),O=np.arange(0,360,5.))[:4]);return k,inc,x[0],x[4][0]<=inc<=x[4][1],x[5][0]<=inc<=x[5][1]
if __name__=='__main__':
    for k,s in S.items():
        D=prep(k);n=noise(D,s);f,m=flux(k,D);a=scan(D,s,n);b=scan(D,s,n,vim=f);x,y=summ(*a[:4]),summ(*b[:4]);print(k,'flux matched %d of %d, swing %.2f; with pulsation shift: chi2 %.1f -> %.1f (2 more numbers), tilt %.0f -> %.0f (3s %.0f-%.0f), size %.3f -> %.3f'%(m,len(D),np.ptp(f),x[3],y[3],x[0],y[0],*y[5],x[2],y[2]))
        T=np.arange(-60,60.1,3.);v=np.array([scan(D,s,n,(s['P'],s['T0']+d,s['e'],np.radians(s['w'])),I=np.arange(2,180,3.),O=np.arange(0,360,5.))[0].min() for d in T]);p=np.polyfit(T[v<v.min()+6],v[v<v.min()+6],2);print('   closest approach from positions minus from velocities: %.0f +- %.0f days'%(-p[1]/2/p[0],p[0]**-.5))
    J=[(k,100+j,i) for k,i in(('FO Car',54),('IT Car',66),('SY Nor',134)) for j in range(40)]
    with Pool(9) as p:R=p.map(plant,J,chunksize=2)
    for k in S:
        q=np.array([r[2:] for r in R if r[0]==k],float);print(k,'planted 40: mean tilt %.1f (true %d), scatter %.1f, inside 1s %d, inside 3s %d'%(q[:,0].mean(),[r[1] for r in R if r[0]==k][0],q[:,0].std(),q[:,1].sum(),q[:,2].sum()))
