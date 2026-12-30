"""Light of a tidally stretched giant: surface of equal Roche potential, gravity darkening T ~ g^beta, black body at 0.68 micron, linear edge darkening. Makes a table of the first three cosine waves for mass ratio, filling and tilt -> grid.npz"""
import numpy as np
from multiprocessing import Pool
Q=np.array([.6,1.,1.5,2.,3.,4.5,7.,12.]); FI=np.array([.6,.7,.78,.85,.9,.94,.97,.995]); IN=np.radians([25,35,45,55,65,75,90]); BE=np.array([.06,.08,.12]); LD=np.array([.55,.7])
nt,nf=48,96; ct=np.linspace(-1,1,nt+1); ct=(ct[1:]+ct[:-1])/2; ph=(np.arange(nf)+.5)*2*np.pi/nf; CT,PH=np.meshgrid(ct,ph,indexing='ij'); ST=np.sqrt(1-CT**2); N=np.stack([ST*np.cos(PH),ST*np.sin(PH),CT])   # x to the companion, z the axis of the orbit
def pot(r,q): # q=M2/M1, distance 1, giant at the origin
    x,y,z=r*N; return 1/r+q*(1/np.sqrt((x-1)**2+y*y+z*z)-x)+.5*(1+q)*(x*x+y*y)
def grad(r,q):
    x,y,z=r*N; d=((x-1)**2+y*y+z*z)**1.5; return np.stack([-x/r**3-q*(x-1)/d-q+(1+q)*x,-y/r**3-q*y/d+(1+q)*y,-z/r**3-q*z/d])
def egg(q): k=(1/q)**(1/3); return .49*k*k/(.6*k*k+np.log(1+k))
def surf(q,f):
    # potential whose volume radius is f times the volume radius of the lobe
    from scipy.optimize import brentq
    dx=lambda x:-1/x**2-q*(-1)*(1/(1-x)**2)*1-q+(1+q)*x; L=brentq(lambda x:-1/x**2+q/(1-x)**2-q+(1+q)*x,.05,.95); target=f*egg(q)
    def shape(P):
        lo=np.full(CT.shape,1e-3); hi=np.full(CT.shape,L*.99999)
        for _ in range(45): m=(lo+hi)/2; g=pot(m,q)>P; lo=np.where(g,m,lo); hi=np.where(g,hi,m)
        return (lo+hi)/2
    vol=lambda r:((r**3).mean())**(1/3); a,b=1/L+q*(1/(1-L)-L)+.5*(1+q)*L*L,None; lo=a*1.00001; hi=a*4
    for _ in range(40):
        m=(lo+hi)/2; v=vol(shape(m)); lo,hi=(m,hi) if v>target else (lo,m)
    return shape((lo+hi)/2)
def one(a):
    q,f=a; r=surf(q,f); g=-grad(r,q); G=np.sqrt((g**2).sum(0)); n=g/G*1.; n=n*np.sign((n*N).sum(0)); dA=r*r/np.clip((n*N).sum(0),.2,None); pp=np.arange(0,1,1/48); O=np.zeros((len(IN),len(BE),len(LD),3))
    for bi,be in enumerate(BE):
        T=4500*(G/np.average(G,weights=dA))**be; B=1/(np.exp(14388/(.68*T))-1)
        for li,u in enumerate(LD):
            for ii,i in enumerate(IN):
                m=[]
                for p in pp:   # phase 0: giant in front, companion behind it
                    s=np.array([-np.sin(i)*np.cos(2*np.pi*p),np.sin(i)*np.sin(2*np.pi*p),np.cos(i)]); mu=np.tensordot(s,n,1); k=mu>0; m.append((B*dA*mu*(1-u+u*mu))[k].sum())
                y=-2.5*np.log10(np.array(m)); O[ii,bi,li]=[2*np.mean(y*np.cos(2*np.pi*h*pp)) for h in(1,2,3)]
    return O
if __name__=='__main__':
    J=[(q,f) for q in Q for f in FI]
    with Pool(9) as p: R=np.array(p.map(one,J)).reshape(len(Q),len(FI),len(IN),len(BE),len(LD),3)
    np.savez('grid.npz',R=R,Q=Q,F=FI,I=IN,B=BE,L=LD); print('q 2, filling .85, edge on, beta .08:',R[3,3,-1,1,0].round(4),' filling .995:',R[3,-1,-1,1,0].round(4),' filling .6:',R[3,0,-1,1,0].round(4)); 
    q,f=2.,.6; print('simple formula at filling .6: %.4f'%(1.0857*.15*(15+.55)*(1+.31*0+4*.08*14388/(.68*4500)/4*1.0)/(3-.55)*q*(f*egg(q))**3))
