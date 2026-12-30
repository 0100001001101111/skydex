"""Three-body fits to own times. a: all angles free; retrograde / forward starts; flat; light time only."""
import rebound,numpy as np,pandas as pd,sys,json
from scipy.optimize import least_squares
from multiprocessing import Pool
T0,P=139.304542,12.26487906; G=0.000295912208; AU=.0057755183
B=pd.read_csv('best.csv'); ep=B.epoch.values.astype(int); oc=B.oc.values; er=np.hypot(B.err.values,.4); mA=1.24
KA=14.19/1731.456
mB=.17
for _ in range(50): mB=KA*(P/(2*np.pi*G))**(1/3)*(mA+mB)**(2/3)
def sky(p,eps,want=False):   # p: mC,P3,sqrt e cos w, sqrt e sin w, mean longitude, inclination(deg), node(deg), dP, dT (minutes), i1
    mC,P3,h,k,lam,i3,Om=p[:7]; dP=dT=0; i1=90.; s=rebound.Simulation(); s.G=G; s.integrator='whfast'; s.dt=P/80; s.t=T0-3.
    e=min(h*h+k*k,.8); w=np.arctan2(k,h); s.add(m=mA); PB=P+dP/1440
    # B in front of A at T0: B at +z ; observer at +z
    s.add(m=mB,P=PB,e=0,inc=np.radians(i1),Omega=0,f=np.pi/2-2*np.pi*(3.+dT/1440)/PB); s.add(m=mC,P=P3,e=e,inc=np.radians(i3),Omega=np.radians(Om),pomega=None,omega=w,M=lam-w) ; s.move_to_com()
    o=[];b=[];off=0;sl=0;pn=None
    for n in eps:
        t=T0+n*P+off+(0 if pn is None else sl*(n-pn))
        for it in range(3):
            if it<2: s.integrate(t,exact_finish_time=1)
            A,q=s.particles[0],s.particles[1]; r=np.array([q.x-A.x,q.y-A.y]);v=np.array([q.vx-A.vx,q.vy-A.vy]); R=-G*(mA+mB)/((q.x-A.x)**2+(q.y-A.y)**2+(q.z-A.z)**2)**1.5
            d=-(r@v)/(v@v+R*(r@r)); 
            if it==1 or abs(d)<.02: break
            t+=np.clip(d,-1,1)
        new=s.t+d-T0-n*P; sl=0 if pn is None else (new-off)/(n-pn); off=new; pn=n
        o.append(((s.t+d)-A.z*AU-T0-n*P)*1440); b.append(((r+v*d)*[1,1])[1])
    return np.array(o),np.array(b)
def lin(m,o,e): X=np.column_stack([np.ones(len(ep)),ep]); w=1/e; c,*_=np.linalg.lstsq(X*w[:,None],(o-m)*w,rcond=None); return (o-m-X@c)*w
