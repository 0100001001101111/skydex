import numpy as np
from spin import *
for s in (41,):
    t,f=np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T; p=np.arange(3.6,6.21,.05); open('p_%d.csv'%s,'w').write('x,y\n'+''.join('%.2f,%.2f\n'%(P,fit(t,f,P)/1e3) for P in p))
for s in (14,47):
    t,f=np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T; open('p_%d.csv'%s,'w').write('x,y\n'+''.join('%.2f,%.2f\n'%(P,fit(t,f,P)/1e3) for P in p))
