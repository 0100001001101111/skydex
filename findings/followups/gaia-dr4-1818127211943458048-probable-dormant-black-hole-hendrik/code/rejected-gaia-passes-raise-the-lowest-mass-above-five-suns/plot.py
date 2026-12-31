import numpy as np
from predict import pred
from ztfpos import P,it
Q=np.load('d/post_all.npy');yr=np.arange(2010,2030.01,.1);B=pred(Q,yr)[:,:len(yr)]
i=np.argmin(((B-np.median(B,0))**2).sum(1));np.savetxt('p_orbit.csv',np.c_[yr,B[i]],fmt='%.3f',delimiter=',',header='x,y',comments='')
print('typical orbit P %.2f M %.1f'%(Q[i,1],Q[i,-1]))
L=np.load('d/post_gaia.npy');L=L[L[:,1]>15];C=pred(L,yr)[:,:len(yr)];j=np.argmin(((C-np.median(C,0))**2).sum(1));np.savetxt('p_long.csv',np.c_[yr,C[j]],fmt='%.3f',delimiter=',',header='x,y',comments='');print('long orbit P %.1f'%L[j,1])
G=np.loadtxt('ground.csv',delimiter=',',skiprows=1);e=G[:,1]-P[it,2]*(G[:,0]-2017.5);c={1:0,2:np.median(Q[:,16]),3:np.median(Q[:,18])};print('constant east/north g',c[2],np.median(Q[:,17]),'r',c[3],np.median(Q[:,19]))
for s,n in((1,'ps1'),(2,'g'),(3,'r')): k=G[:,5]==s;np.savetxt(f'p_{n}.csv',np.c_[G[k,0],e[k]-c[s]],fmt='%.3f',delimiter=',',header='x,y',comments='')
