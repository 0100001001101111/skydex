"""ground.csv: Pan-STARRS mean point (set 1, neighbour's pull taken out) and yearly ZTF points (set 2 g, 3 r; constant offset left free)."""
import numpy as np
from ztfpos import *
PM=P[it,2:4];o=[(2011.6,-11.0,3.9,2.7,4.7,1)]
for b,s in(('g',2),('r',3)):
    O=np.load(f'd/zres_{b}.npy');like=[i for i in np.unique(O[:,0]).astype(int) if i!=it and abs(P[i,4]-P[it,4])<1.2 and P[i,6]<1.2 and np.hypot(*pull[i])<15]
    T=[yearly(O,it,a) for a in(2,3)];e=[]
    for a in(0,1):
        S=[yearly(O,i,a+2) for i in like];S=np.array([z[:,1]-np.median(z[:,1]) for z in S if len(z)==len(T[a])]);e.append(np.maximum(1.48*np.median(abs(S-np.median(S,0)),0),T[a][:,2]))
        T[a][:,1]-=np.median(S,0)
    for j in range(len(T[0])): o.append((T[0][j,0],T[0][j,1],max(e[0][j],2),T[1][j,1],max(e[1][j],2),s))
o=[(y,a+PM[0]*(y-2017.5),da,c+PM[1]*(y-2017.5),dc,s) for y,a,da,c,dc,s in o]
np.savetxt('ground.csv',o,fmt='%.3f',delimiter=',',header='year,e,de,n,dn,set',comments='')
