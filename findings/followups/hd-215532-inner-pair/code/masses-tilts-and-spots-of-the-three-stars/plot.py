import numpy as np
P=np.load('fit_e.npz')['p'][8]; TI=np.load('fit_e.npz')['p'][9]+936.875
for s in (1,95,103):
    t,f=np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T; u=((t-TI)/P)%1; b=np.arange(0,1,.04); open('p_%d.csv'%s,'w').write('x,y\n'+''.join('%.2f,%.2f\n'%(x+.02,1e3*(np.median(f[(u>=x)&(u<x+.04)])-1)) for x in b if ((u>=x)&(u<x+.04)).sum()>3))
