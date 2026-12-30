"""Depth of the dip at given times in a flattened light curve; error from the points, real noise from other phases"""
import numpy as np,pandas as pd
P0,T0,DEEP,WHOLE=.1937565,2459466.1997,.25/24,.32/24
def shape(dt,exp):   # trapezoid averaged over the exposure
    s=np.zeros_like(dt); k=np.linspace(-.5,.5,7)*exp
    for u in k: a=np.abs(dt+u); s+=np.clip((WHOLE/2+.0002-a)/((WHOLE-DEEP)/2+.0002),0,1)/7
    return s
def depth(t,f,e,T,P,exp,every=1,which=0):
    n=np.round((t-T)/P); dt=t-T-n*P; m=shape(dt,exp); near=np.abs(dt)<.075
    if every>1: near&=(n%every)==which
    a=m[near]; w=1/e[near]**2; y=1-f[near]; W=w.sum(); am=(w*a).sum()/W; ym=(w*y).sum()/W; v=(w*(a-am)**2).sum(); return (w*(a-am)*(y-ym)).sum()/v,v**-.5
