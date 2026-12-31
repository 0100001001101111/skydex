"""Fit the TESS shape with the two possible kinds of third body. Case 1: K dwarf + two M dwarfs. Case 2: two K dwarfs + dark body."""
import numpy as np
from shape import *
A=np.load('A.npy'); rs=np.random.default_rng(1)
def rad(m): a=(2*m)**(1/3)*(4.534/365.25)**(2/3)*215.03; return m*0.98/(2*np.pi*a/4.534)
print('size of disc in days: M pair 0.46 %.4f, K pair 0.68 %.4f'%(rad(.46),rad(.68)))
C={'none (flat)':([.03,0,0,0,0],[.031,2,2,1e-5,1e-5]),'1 K dwarf + 0.46 pair, light each 3-6%':([.9*rad(.46),0,0,.03,.03],[1.1*rad(.46),2,2,.065,.065]),'2 dark body + 0.68 pair, light each 45-55%':([.9*rad(.68),0,0,.45,.45],[1.1*rad(.68),2,2,.55,.55])}
def run(A,show=True):
    r={}
    for n,(l,h) in C.items():
        o=fit(A,(l,h)); r[n[0]]=2*o.cost
        if show: print(n,'chi2 %.1f'%(2*o.cost),np.round(o.x,3))
    return r
if __name__=="__main__":
  for n,k in (('2023',A[:,4]<70),('2025',A[:,4]>70),('all',A[:,4]>0)): print('---',n,k.sum()); run(A[k])
