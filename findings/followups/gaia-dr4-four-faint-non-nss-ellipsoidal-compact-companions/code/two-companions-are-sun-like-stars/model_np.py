"""Light curve of a giant filling (part of) its Roche lobe plus a round companion that may shine. Both eclipses are included.
Giant: tidal (Roche) shape, spinning with the orbit, gravity darkening and limb darkening. Companion: sphere. Circular orbit."""
import numpy as np
NB=50;NA=80
_mu=(np.arange(NB)+.5)/NB*2-1;_ph=(np.arange(NA)+.5)/NA*2*np.pi
MU,PH=[x.ravel() for x in np.meshgrid(_mu,_ph,indexing='ij')];SN=np.sqrt(1-MU**2)
D=np.c_[MU,SN*np.cos(PH),SN*np.sin(PH)]                # x axis points at the companion, z is the orbit pole
def pot(r,q):                                           # q = companion mass / giant mass, units of the separation
    x,y,z=D[:,0]*r,D[:,1]*r,D[:,2]*r
    return 1/r+q*(1/np.sqrt((x-1)**2+y*y+z*z)-x)+.5*(1+q)*(x*x+y*y)
def xl1(q):
    a,b=.01,.99
    for _ in range(50):
        x=(a+b)/2;f=-1/x**2+q*(1/(1-x)**2-1)+(1+q)*x
        if f<0:a=x
        else:b=x
    return x
def shape(q,fill):
    """fill = radius of the point facing the companion, as a share of the distance to the inner Lagrange point"""
    x0=fill*xl1(q);O=1/x0+q*(1/(1-x0)-x0)+.5*(1+q)*x0*x0;lo=np.full(len(D),.02);hi=np.full(len(D),x0*1.0001)
    for _ in range(26):
        m=(lo+hi)/2;k=pot(m,q)>O;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    r=(lo+hi)/2;P=D*r[:,None];d3=((P[:,0]-1)**2+P[:,1]**2+P[:,2]**2)**1.5
    g=-np.c_[-P[:,0]/r**3-q*((P[:,0]-1)/d3+1)+(1+q)*P[:,0],-P[:,1]/r**3-q*P[:,1]/d3+(1+q)*P[:,1],-P[:,2]/r**3-q*P[:,2]/d3]
    G=np.linalg.norm(g,axis=1);n=g/G[:,None];cosb=np.sum(n*D,1);dA=r*r/cosb
    return P,n,G,dA,(np.sum(r**3)/len(r))**(1/3)
_r=np.sqrt((np.arange(12)+.5)/12);_a=np.arange(24)/24*2*np.pi;DR,DA=[x.ravel() for x in np.meshgrid(_r,_a+.1)]
def curve(ph,q,inc,fill,r2,sb,u1=(.8,.65,.55),u2=(.6,.5,.4),y=(.55,.42,.35)):
    """ph: phase, 0 = giant in front. sb: companion/giant surface brightness per band (BP,G,RP). Returns bands x phases, and light share of the companion"""
    P,n,G,dA,rv=shape(q,fill);G=G/np.average(G,weights=dA);si,ci=np.sin(inc),np.cos(inc);out=np.empty((len(sb),len(ph)));lt=np.empty((len(sb),len(ph)))
    W=[dA*G**yy/len(dA)*4*np.pi for yy in y]
    for k,p in enumerate(ph):
        # companion seen from the giant; at phase 0 it is behind (away from us)
        f=2*np.pi*p+np.pi;o=np.array([si*np.cos(f),-si*np.sin(f),ci])   # direction to us in the turning frame
        e1=np.array([np.sin(f),np.cos(f),0]);e2=np.cross(o,e1)
        mu=n@o;v=mu>0;X=P@e1;Y=P@e2;cx,cy,cz=e1[0],e2[0],o[0]
        vis=np.ones(len(mu));frac=np.ones(len(DR))
        d=np.hypot(cx,cy)
        if d<rv*1.6+r2:
            if cz>0:vis=1/(1+np.exp(-np.clip((np.hypot(X-cx,Y-cy)-r2)/.004,-50,50)))
            else:
                th=np.arctan2(Y,X);b=((th+np.pi)/2/np.pi*40).astype(int)%40;R=np.zeros(40);np.maximum.at(R,b,np.hypot(X,Y));R=np.maximum(R,1e-3)
                x=cx+r2*DR*np.cos(DA);yy=cy+r2*DR*np.sin(DA);t=(np.arctan2(yy,x)+np.pi)/2/np.pi*40-.5
                lim=np.interp(t,np.arange(-1,42),np.r_[R[-1],R,R[0],R[1]][:43]);frac=1-1/(1+np.exp(-(lim-np.hypot(x,yy))/.004))
        m2=np.sqrt(1-DR**2)
        for j in range(len(sb)):
            F=np.sum((W[j]*vis*mu*(1-u1[j]*(1-mu)))[v]);L=sb[j]*np.pi*r2*r2*np.mean(frac*(1-u2[j]*(1-m2)));out[j,k]=F+L;lt[j,k]=sb[j]*np.pi*r2*r2*np.mean(1-u2[j]*(1-m2))/(F+L)
    return out,lt.min(1),rv
if __name__=='__main__':
    import time;t=time.time();ph=np.linspace(0,1,81);F,l,rv=curve(ph,1.,np.radians(90),.8,.1,(1,1,1));print(time.time()-t,l,rv)
    # checks: a sphere far away stays flat; hidden light equals the light share; energy facing both quadratures equal
    F,l,rv=curve(np.array([.25,.75,0,.5]),1e-6,np.radians(90),.15,.02,(1,1,1));print('no tides:',F[1]/F[1,0],l)
    F,l,rv=curve(np.linspace(0,.5,6),1.,np.radians(60),.9,.001,(0,0,0));print('dark, tides only (mag)',-2.5*np.log10(F[1]/F[1].max()).round(3),rv)
