"""Light hidden when a round body passes a limb-darkened star."""
import numpy as np
x,wg=np.polynomial.legendre.leggauss(40)
def blocked(d,R,r,u1,u2):
    """light lost (fraction) of a disc of radius R behind a disc of radius r at distance d"""
    q=(x+1)/2; rr=R*np.sin(q*np.pi/2); w=wg/2*np.pi/2*R*np.cos(q*np.pi/2); mu=np.sqrt(np.clip(1-(rr/R)**2,0,1)); I=1-u1*(1-mu)-u2*(1-mu)**2; d=np.maximum(np.asarray(d)[:,None],1e-9)
    c=(rr**2+d**2-r*r)/(2*rr*d+1e-15); a=np.arccos(np.clip(c,-1,1)); return (a*(2*rr*I*w)).sum(1)/(np.pi*R*R*(1-u1/3-u2/6))
