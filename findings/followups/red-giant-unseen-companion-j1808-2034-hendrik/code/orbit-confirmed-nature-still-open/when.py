# common period from Gaia and ZTF together, and dates for observers
import numpy as np,datetime as D
from waves import *
G=gaia('ep/EPOCH_PHOTOMETRY.'+S); Z=ztf('zt/target.csv'); best=[]
for P in np.arange(51.98,52.18,.002):
    c=0;V=[]
    for X in(G,Z):
        for b,(t,m,f) in X.items(): p,s,C,_=rob(np.c_[np.cos(4*np.pi*t/P),np.sin(4*np.pi*t/P),np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P),off((t,m,f))],m); V.append((p[0]+1j*p[1],C[0,0]**.5))
    z=np.array([v for v,_ in V]); e=np.array([max(s,.003) for _,s in V]); u=z/abs(z); w=(abs(z)/e)**2; mu=(u*w).sum(); mu/=abs(mu); c=(w*np.angle(u/mu)**2).sum(); best.append((c,P,np.angle(mu)))
c,P,a=min(best); ok=[x[1] for x in best if x[0]<c+max(1,c/4)]; T=a/4/np.pi*P
while abs(((T-6.83)/P+.5)%1-.5)>.2: T+=P/2
T%=P; print('period %.3f (%.3f-%.3f), misfit of phases %.1f for 5 bands; companion in front at BJD %.2f + %.3f n'%(P,min(ok),max(ok),c,2457000+T,P)); n0=int(np.ceil((4406.5-T)/P))   # 1 January 2027 = 4406.5
f=lambda t:(D.datetime(2027,1,1)+D.timedelta(days=t-4406.5)).strftime('%d %b %Y')
for n in range(n0-1,n0+5): x=T+n*P; print('  recedes fastest %s | companion in front %s | approaches fastest %s | companion behind %s'%tuple(f(x+k*P) for k in(-.25,0,.25,.5)))
