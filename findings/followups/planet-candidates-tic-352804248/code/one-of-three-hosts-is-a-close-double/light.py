"""TESS light of the three stars from 11x11 pixel cutouts, own aperture and own trend removal. Fit of the dip shape per sector and together.
python3 light.py <TIC>"""
import sys,glob,re,json,numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
C={'352804248':(10.0573,3541.9377-0,6.1),'423270845':(2.59679,3559.9472,2.6),'91027771':(4.93635,3562.2277,7.4)}
def cut(f):
    h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2)); return t[ok],F[ok]
def ph(t,P,T0): return (t-T0+P/2)%P-P/2
def light(f,P,T0,L):
    t,F=cut(f); n=max(1,round(1/48/np.median(np.diff(t))))
    m=np.median(F,0); e=np.ones(m.shape,bool); e[2:-2,2:-2]=0; faint=m<np.percentile(m,30)
    B=np.median(F[:,faint],1); G=F-B[:,None,None]; best=None; yy,xx=np.mgrid[:11,:11]-5
    out=np.abs(ph(t,P,T0))>.6*L/24
    for r in (1.1,1.5,2.1,2.6):
        ap=xx**2+yy**2<=r*r; y=G[:,ap].sum(1); y=y/np.median(y); s=np.median(np.abs(np.diff(y[::n])))
        if best is None or s<best[0]: best=(s,r,y,ap)
    y=best[2]; 
    # trend: running spline through points outside dips, knots 1.0 d, per piece without gaps
    k=np.ones(len(t),bool); cutp=np.r_[0,np.flatnonzero(np.diff(t)>.3)+1,len(t)]; tr=np.full(len(t),np.nan)
    from scipy.interpolate import LSQUnivariateSpline as S
    for a,b in zip(cutp[:-1],cutp[1:]):
        if t[b-1]-t[a]<1.5: continue
        g=np.zeros(len(t),bool); g[a:b]=out[a:b]&(t[a:b]>t[a]+.1)
        for _ in range(5):
            kn=np.linspace(t[a],t[b-1],max(2,int((t[b-1]-t[a])/1.2)+1))[1:-1]; kn=np.array([x for x in kn if ((t[g]>x-1.0)&(t[g]<x+1.0)).sum()>10*1])
            try: s=S(t[g],y[g],kn,k=3)
            except Exception: s=np.poly1d(np.polyfit(t[g],y[g],3))
            r=y-s(t); sd=1.4826*np.median(np.abs(r[g])); g&=np.abs(r)<4*sd
        tr[a:b]=s(t[a:b])
    z=y/tr; ok=np.isfinite(z); r=z-1; sd=1.4826*np.nanmedian(np.abs(r[out&ok])); ok&=(r<5*sd)&((r>-5*sd)|~out)
    return t[ok],z[ok],best[1],n,G[ok],m
def binned(t,z,w=1/48):
    b=np.floor(t/w).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); T=np.bincount(i,t)/n; Z=np.bincount(i,z)/n; g=n>=.5*np.median(n); return T[g],Z[g]
def shape(x,k,b,T,u=(.32,.24),ex=.5):  # x hours from mid; T = first to last contact, hours
    v=2*np.sqrt(max((1+k)**2-b*b,1e-6))/T; X=(x[:,None]+np.linspace(-.5,.5,9)*ex)*v; z=np.sqrt(X*X+b*b)
    A=np.where(z>=1+k,0,np.where(z<=1-k,k*k,0)); p=(z>abs(1-k))&(z<1+k); zz=z[p]; c0=np.arccos(np.clip((k*k+zz**2-1)/(2*k*zz),-1,1)); c1=np.arccos(np.clip((1-k*k+zz**2)/(2*zz),-1,1)); A[p]=(k*k*c0+c1-.5*np.sqrt(np.clip(4*zz**2-(1+zz**2-k*k)**2,0,None)))/np.pi
    mu=np.sqrt(np.clip(1-np.minimum(z,.995)**2,0,1)); I=(1-u[0]*(1-mu)-u[1]*(1-mu)**2)/(1-u[0]/3-u[1]/6); return -(A*I).mean(1)
def star(T):
    P,T0,L=C[T]; D=[]
    for f in sorted(glob.glob(f'd/tc_{T}_*/*.fits')):
        s=int(re.search(r'tc_\d+_(\d+)',f)[1]); t,z,r,n,G,m=light(f,P,T0,L); a,b=binned(t,z); sd=1.4826*np.median(np.abs(b[np.abs(ph(a,P,T0))>.6*L/24]-1)); D.append((s,a,b,sd,r))
    return P,T0,L,D
if __name__=='__main__':
    T=sys.argv[1]; P,T0,L,D=star(T); print(T)
    for s,a,b,sd,r in D:
        p=ph(a,P,T0)*24; i=np.abs(p)<.3*L; o=(np.abs(p)>.6*L)&(np.abs(p)<2*L); E=np.round((a[i]-T0)/P).astype(int)
        print('S%d aperture %.1f px, scatter %.0f ppm per 30 min; dips:'%(s,r,sd*1e6),[(int(e),round(1e2*(b[o&(np.round((a-T0)/P)==e)].mean()-b[i][E==e].mean()),3),int((E==e).sum())) for e in np.unique(E)])
    X=np.concatenate([d[1] for d in D]);Y=np.concatenate([d[2] for d in D]);W=np.concatenate([np.full(len(d[1]),d[3]) for d in D])
    q=np.abs(ph(X,P,T0))*24<3*L; X,Y,W=X[q],Y[q],W[q]
    def mod(p): return shape(((X-p[0]-T0+p[1]*0+P/2)%P-P/2)*24 if 0 else (ph(X,P+p[1],T0+p[0]))*24,p[2],p[3],p[4])+1+p[5]
    best=None
    for b in (.05,.3,.5,.65,.8,.9,.97):
        f=lambda p:(Y-mod(np.r_[p[:3],b,p[3:]]))/W; r=least_squares(f,[0,0,np.sqrt(-1*(np.median(Y[np.abs(ph(X,P,T0))*24<.2*L])-1)),L,0],x_scale=[.01,1e-4,.01,.3,1e-4]); c=2*r.cost; g=np.sqrt(max(1,c/len(X))); cov=np.linalg.inv(r.jac.T@r.jac)**1*g*g
        # density of the star from length, circular orbit
        k=r.x[2]; aR=np.sqrt((1+k)**2-b*b*(1-np.sin(np.pi*r.x[3]/24/P)**2))/np.sin(np.pi*r.x[3]/24/P); rho=(aR**3)/(P+r.x[1])**2*.01342
        print('b %.2f chi2 %.1f/%d  dT0 %.4f+-%.4f d dP %.6f+-%.6f k %.4f+-%.4f T14 %.2f+-%.2f h  a/R %.2f density %.3f Sun'%(b,c,len(X),r.x[0],cov[0,0]**.5,r.x[1],cov[1,1]**.5,k,cov[2,2]**.5,r.x[3],cov[3,3]**.5,aR,rho))
