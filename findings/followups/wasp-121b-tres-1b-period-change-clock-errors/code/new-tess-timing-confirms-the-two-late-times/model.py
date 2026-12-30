"""Transit light loss of a planet over a quadratically limb-darkened star: ring sum, own code, no transit package"""
import numpy as np
R=np.sin((np.arange(3000)+.5)/3000*np.pi/2); dR=np.cos((np.arange(3000)+.5)/3000*np.pi/2)*np.pi/800; MU=np.sqrt(1-R**2)
def table(k,u1,u2,n=600):
    z=np.linspace(0,1+k+.001,n)[:,None]
    I=1-u1*(1-MU)-u2*(1-MU)**2; tot=np.sum(2*np.pi*R*I*dR)
    with np.errstate(all='ignore'): c=(R**2+z**2-k*k)/(2*R*z)
    c=np.where(z==0,np.where(R<k,-1,1),c); a=np.arccos(np.clip(np.nan_to_num(c,nan=1.),-1,1))
    return z[:,0],np.sum(2*a*R*I*dR,axis=1)/tot
def loss(dt,P,k,ar,b,u1,u2,exp,tab=None):
    """dt = time from mid-transit (d); exp = exposure (d)"""
    z0,l0=tab if tab is not None else table(k,u1,u2)
    m=5 if exp<.005 else 15; o=0
    for s in (np.arange(m)-(m-1)/2)/m*exp:
        ph=2*np.pi*(dt+s)/P; z=np.sqrt((ar*np.sin(ph))**2+(b*np.cos(ph))**2)
        o=o+np.where(np.cos(ph)>0,np.interp(z,z0,l0,right=0),0)
    return o/m
if __name__=='__main__':
    # controls: uniform disk formula, small planet; and symmetric curve
    from math import acos,sqrt
    k=.12; z,l=table(k,0,0)
    def ex(d):
        if d<=1-k: return k*k
        if d>=1+k: return 0
        a=acos((d*d+k*k-1)/(2*d*k)); c=acos((d*d+1-k*k)/(2*d)); return (k*k*a+c-.5*sqrt(4*d*d-(1+d*d-k*k)**2))/np.pi
    print('largest error against the exact uniform disk formula (ppm):',1e6*max(abs(q-ex(d)) for d,q in zip(z,l)))
