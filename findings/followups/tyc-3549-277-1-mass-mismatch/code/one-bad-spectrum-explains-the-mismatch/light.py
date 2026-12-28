"""What the two results mean: sky orbit against speed swing for TYC 3549-277-1."""
import numpy as np,sys
P=919.6;e=.325;si=np.sin(np.radians(130.3));plx=3.562+.052;a0=1.215/plx
Kd=2*np.pi*a0/(P/365.25)*si/np.sqrt(1-e*e)*4.74047
print('K of a dark companion %.2f km/s'%Kd)
def m2(a,M1):
    f=a**3/(P/365.25)**2;g=np.linspace(.01,5,100000);return g[np.argmin(abs(g**3/(g+M1)**2-f))]
for K in(3.21,3.6,4.,4.5,5.,5.43):
    a1=a0*K/Kd;print('K %.2f: '%K,'; '.join('star %.2f companion %.2f light share %.3f'%(M,m2(a1,M),(1-Kd/K)*m2(a1,M)/(m2(a1,M)+M)) for M in(1.34,1.5)))
