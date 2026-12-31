"""Three stars, full gravity: how far would the third star of the Gaia orbit shift the eclipses? Compared with the measured times.
usage: nbody.py seed n  (vectorised, Yoshida 4th order)"""
import sys,numpy as np
from multiprocessing import Pool
import orbit as Ob
G=2.9591220828559e-4;CL=173.1446;PI=21.2343;OFF=10.4987
D=np.loadtxt('times.csv',delimiter=',',skiprows=1);err=np.hypot(D[:,4],1.5/1440)
def draws(n,seed):   # outer orbits allowed by the Gaia passes: grid of P,T0,e, the rest linear
    r=np.random.default_rng(seed);t=Ob.t;y=Ob.D[:,3]*Ob.W;C=[];K=[]
    for _ in range(9000):
        P=r.uniform(1050,2600);e=r.uniform(0,.93);T0=936.875+r.uniform(-.5,.5)*P;X,Y=Ob.kp(P,T0,e);A=np.c_[Ob.B,X*Ob.sn,X*Ob.cs,Y*Ob.sn,Y*Ob.cs]*Ob.W[:,None];q,R=np.linalg.qr(A);z=q.T@y;c=y@y-z@z
        th=np.linalg.solve(R,z+r.normal(size=9));B_,A_,G_,F_=th[5:9];u=(A_**2+B_**2+F_**2+G_**2)/2;v=A_*G_-B_*F_;a=np.sqrt(u+np.sqrt(max(u*u-v*v,0)));C.append(c+2*np.log(abs(np.diag(R))).sum()+8*np.log(a));K.append((P,e,T0,A_,B_,F_,G_,a,v,th[4]))
    C=np.array(C);w=np.exp(-(C-C.min())/2);i=r.choice(len(C),n,p=w/w.sum());return np.array(K)[i],r
def elements(k):
    A,B,F,Gg,a,v=k[:,3],k[:,4],k[:,5],k[:,6],k[:,7],k[:,8];ci=np.clip(v/a**2,-1,1);s=np.arctan2(B-F,A+Gg);d=np.arctan2(-B-F,A-Gg);return (s+d)/2,(s-d)/2,np.arccos(ci)   # omega, Omega, i
def state(a,e,w,O,i,M,mu):  # position (north, east, away) and speed
    E=M+e*np.sin(M)
    for _ in range(60):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=np.sqrt(mu/a**3);b=np.sqrt(1-e*e);x,y=a*(np.cos(E)-e),a*b*np.sin(E);f=n/(1-e*np.cos(E));vx,vy=-a*np.sin(E)*f,a*b*np.cos(E)*f;cw,sw,cO,sO,ci,si=np.cos(w),np.sin(w),np.cos(O),np.sin(O),np.cos(i),np.sin(i)
    Pv=np.array([cw*cO-sw*sO*ci,cw*sO+sw*cO*ci,sw*si]);Qv=np.array([-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci,cw*si]);return Pv*x+Qv*y,Pv*vx+Qv*vy
def acc(p,m):
    d01,d02,d12=p[1]-p[0],p[2]-p[0],p[2]-p[1];c=lambda d:d/((d*d).sum(0))**1.5;a,b,c_=c(d01),c(d02),c(d12);return G*np.array([m[1]*a+m[2]*b,-m[0]*a+m[2]*c_,-m[0]*b-m[1]*c_])
def simulate(k,mA,mB,m3,dO,ii,ec,es,flip,t0=3118.9503,plx=.51,dt=.1):
    """returns times of eclipses nearest to the measured ones"""
    n=len(k);w,O,i=elements(k);w=w+np.pi*flip;O=O+np.pi*flip;P,e,T0=k[:,0],k[:,1],k[:,2];M=mA+mB+m3;aout=(G*M*(P/2/np.pi)**2)**(1/3)
    # orbit of the pair about the common centre = photocentre orbit; third star opposite
    r3,v3=state(aout,e,w,O,i,2*np.pi*(t0-T0)/P,G*M);ein=np.hypot(ec,es);win=np.arctan2(es,ec);mu=G*(mA+mB);ain=(mu*(PI/2/np.pi)**2)**(1/3)
    # inner: star B relative to A; eclipse A at t0 when B is in front (away<0): omega_B+nu=-90 deg
    nu=-np.pi/2-win;E=2*np.arctan2(np.sqrt(1-ein)*np.sin(nu/2),np.sqrt(1+ein)*np.cos(nu/2));Mi=E-ein*np.sin(E);ri,vi=state(ain,ein,win,O+dO,ii,Mi,mu)
    # pair at +m3/M * r3 , third at -(mAB/M) r3
    cb,vb=r3*m3/M,v3*m3/M;p0=np.array([cb-ri*mB/(mA+mB),cb+ri*mA/(mA+mB),-r3*(mA+mB)/M]);u0=np.array([vb-vi*mB/(mA+mB),vb+vi*mA/(mA+mB),-v3*(mA+mB)/M]);m=[mA,mB,m3];ev=[]
    c1=1/(2-2**(1/3));cs=[c1/2,(1-2**(1/3))*c1/2+0*c1,(1-2**(1/3))*c1/2,c1/2];cs=[c1/2,(c1+(1-2*c1))/2,(c1+(1-2*c1))/2,c1/2];ds=[c1,1-2*c1,c1]
    for sg,T in((-1,770),(1,1100)):
        p,u,tt=p0.copy(),u0.copy(),t0;h=sg*dt;rel=p[1]-p[0];rv=u[1]-u[0];f0=(rel[:2]*rv[:2]).sum(0)
        for s in range(int(T/dt)):
            for a in range(3):p=p+cs[a]*h*u;u=u+ds[a]*h*acc(p,m)
            p=p+cs[3]*h*u;tt+=h;rel=p[1]-p[0];rv=u[1]-u[0];f=(rel[:2]*rv[:2]).sum(0);x=np.where((f0*f<=0)&((f-f0)*sg>0))[0]
            if len(x):
                ac=acc(p,m);ra=(ac[1]-ac[0])[:2,x];q=rel[:2,x];qv=rv[:2,x];fd=(qv**2).sum(0)+(q*ra).sum(0);te=tt-f[x]/fd;zc=(mA[x]*p[0][2,x]+mB[x]*p[1][2,x])/(mA+mB)[x];ev+=[(j,te_+z_/CL,a_<0) for j,te_,z_,a_ in zip(x,te,zc,rel[2,x])]
            f0=f
    ev=np.array(ev,float);out=np.full((n,len(D)),np.nan)
    for j in range(n):
        for h,isA in((0,1),(1,0)):
            q=np.sort(ev[(ev[:,0]==j)&(ev[:,2]==isA)][:,1]);
            if len(q)<50:continue
            # cycle counting along the sequence, anchored at t0
            c0=np.argmin(abs(q-(t0+(OFF if h else 0))));kk=np.where(D[:,1]==h)[0];ix=c0+D[kk,2].astype(int);ok=(ix>=0)&(ix<len(q));out[j,kk[ok]]=q[ix[ok]]
    return out
A_=np.c_[np.ones(len(D)),D[:,2],D[:,1]]
def oc(T,e=err):
    w=1/e;q=np.linalg.lstsq(A_*w[:,None],T*w,rcond=None)[0];return T-A_@q
def prep(n,seed,**kw):
    k,r=draws(n,seed);mA=r.uniform(1.15,1.6,n);mB=mA*r.uniform(.9,1.1,n);plx=r.normal(.50,.02,n);aph=k[:,7]/plx;m3=np.full(n,.7)
    for _ in range(100):m3=aph*((mA+mB+m3)**2/(k[:,0]/365.25)**2)**(1/3)
    dO=r.uniform(-np.pi,np.pi,n);ii=np.radians(r.uniform(88,92,n));es=r.uniform(-.06,.06,n);return k,mA,mB,m3,dO,ii,np.full(n,0.)+.0088*np.where(r.random(n)<2,1,1),es,r.integers(0,2,n)
def job(s):
    a=prep(110,s);T=simulate(*a);res=[]
    for j in range(len(T)):
        if np.isnan(T[j]).any():continue
        o=oc(T[j]);d=oc(D[:,3]);res.append((np.degrees(a[4][j]),a[3][j],a[0][j,0],a[0][j,1],np.sqrt((o*o).mean())*1440,np.ptp(o)*1440,(((d-o)/err)**2).sum(),(T[j]-T[j][D[:,1]==0].mean())[0],a[1][j]+a[2][j]))
    return np.array(res)
if __name__=='__main__':
    d=oc(D[:,3]);print('measured: rms %.1f min, chi2 of a steady clock %.1f of %d'%(d.std()*1440,((d/err)**2).sum(),len(D)-3))
    with Pool(9) as p:R=np.concatenate(p.map(job,range(int(sys.argv[1]))))
    np.save('d/nb.npy',R);q=lambda v:'%.2f (%.2f-%.2f)'%tuple(np.percentile(v,[50,2.5,97.5]));print(len(R),'systems; third star',q(R[:,1]),'P',q(R[:,2]),'e',q(R[:,3]),'rms shift min',q(R[:,4]))
    m=abs(R[:,0]);
    for lo,hi in((0,20),(20,40),(40,60),(60,80),(80,100),(100,120),(120,140),(140,160),(160,180)):
        g=(m>=lo)&(m<hi);print('angle between orbits %d-%d: %d, rms shift %s min, chi2 median %.0f best %.0f, as good as steady clock+9: %d'%(lo,hi,g.sum(),q(R[g,4]),np.median(R[g,6]),R[g,6].min(),(R[g,6]<((d/err)**2).sum()+9).sum()))
