import csv,numpy as np
from joint import tk,vk,rvc
P,ph=124.85,.32;v,e=np.loadtxt('speeds.csv',delimiter=',',skiprows=1).T[1:];t=np.loadtxt('speeds.csv',delimiter=',',skiprows=1)[:,0]
g=lambda t:((t-57912)/P-ph)%1;w=lambda n,a:np.savetxt(n,a,fmt='%.3f',delimiter=',',header='x,y',comments='')
f=2*np.pi*g(tk);A=np.c_[np.cos(f),np.ones(10)];q=np.linalg.lstsq(A,vk,rcond=None)[0];i=np.argsort(g(tk));w('p_keck.csv',np.c_[g(tk),vk-q[1]][i])
v=v/1.075;v=v-np.average(v,weights=1/(e**2+45**2));b=np.floor(((g(t)+1/12)%1)*6).astype(int);R=[(k/6,np.average(v[b==k],weights=1/(e[b==k]**2+45**2)),(1/(1/(e[b==k]**2+45**2)).sum())**.5,(b==k).sum()) for k in range(6)];print('Gaia bins phase, speed, error, spectra',np.round(R,2).tolist());w('p_gaia.csv',np.array(R)[:,:2]);x=np.arange(0,1.001,.01);w('p_orbit.csv',np.c_[x,q[0]*np.cos(2*np.pi*x)]);print('Keck K on the joint orbit %.1f'%q[0])
