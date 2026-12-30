# plot data for TYC 6558-2721-1: speeds of the star and of the companion's lines over the orbit
import numpy as np
a=np.genfromtxt('v_TYC6558.csv',delimiter=',',names=True); k=abs(a['companion'])<100; H=np.cos(2*np.pi*a['phase']); w=1/a['error']**2; A=np.c_[np.ones(k.sum()),H[k]]; p=np.linalg.lstsq(A*w[k,None]**.5,a['companion'][k]*w[k]**.5,rcond=None)[0]; print(len(a),k.sum(),p)
s=np.genfromtxt('s_TYC6558.csv',delimiter=',',names=True); x=np.load('x_TYC6558_all.npy'); ph=(s['btjd']/x[2]-x[1])%1
f=lambda n,X,Y:open(n,'w').write('phase,kms\n'+''.join('%.3f,%.1f\n'%z for z in zip(X,Y))); f('p_star.csv',ph,s['velocity']); f('p_comp.csv',a['phase'][k],a['companion'][k]-p[0]); g=np.linspace(0,1,41); f('p_l1.csv',g,74.5*np.cos(2*np.pi*g)); f('p_l2.csv',g,-15.1*np.cos(2*np.pi*g))
