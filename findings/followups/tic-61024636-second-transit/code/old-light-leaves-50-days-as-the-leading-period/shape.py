"""Own fit of a dip with sloping sides to the TESS dip of 2020, then its middle time in the HATPI night (entry's points), with night-long drifts allowed. Writes t2.csv: how well each middle time fits"""
import numpy as np
from scipy.optimize import minimize
def trap(h,d,t14,t23): return d*np.clip((t14/2-abs(h))/((t14-t23)/2),0,1)
if __name__=='__main__':
    a=np.loadtxt('entry/tess_dip_2020.csv',delimiter=',',skiprows=1); t=a[:,0]-2457000; y=a[:,1]
    if y[abs(t-2054.313)<.05].mean()<0: y=-y
    def res(p):
        h=(t-p[0])*24
        if not (0<p[3]<p[2]-.1 and abs(p[0]-2054.313)<.1 and p[2]<8): return 1e9
        i=abs(h)<10; r=y[i]-trap(h[i],p[1],p[2],p[3]); A=np.c_[np.ones(i.sum()),h[i]]; r=r-A@np.linalg.lstsq(A,r,rcond=None)[0]; return (r**2).sum()
    b=min((minimize(res,[2054.31,15,5.4,x],method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-5,fatol=1e-6,initial_simplex=np.array([[2054.31,15,5.4,x],[2054.33,15,5.4,x],[2054.31,17,5.4,x],[2054.31,15,6.2,x],[2054.31,15,5.4,x+.7]]))) for x in (1,2.5,4)),key=lambda q:q.fun); print('TESS: middle %.4f depth %.2f mmag, whole length %.2f h, flat bottom %.2f h'%tuple(b.x))
    T1,D,t14,t23=b.x; print('hours with more than half the depth: %.2f'%((t14+t23)/2))
    H=[l.split(',') for l in open('entry/hatpi_night_2023.csv').read().split()[1:]]
    g=np.arange(3105.70,3105.8201,.001); out=[g]
    for L in ('EPD','TFA'):
        q=[(float(x[0])-2457000,float(x[1])) for x in H if x[3]==L]; q=np.array(q); th=np.unique(q[:,0]); v=np.array([np.mean(q[q[:,0]==x,1]) for x in th]); 
        if v[:3].mean()<0: v=-v
        c=[]
        for x in g:                       # depth free, level of the night free within 3 mmag of the other nights
            M=np.c_[trap((th-x)*24,1,t14,t23),np.ones(len(th))]; P=np.diag([0,1/3**2]); s=2.0
            w=np.linalg.solve(M.T@M/s**2+P,M.T@v/s**2); r=v-M@w; c.append((r**2).sum()/s**2+w@P@w)
        c=np.array(c); k=c.argmin(); sc=np.sqrt(max(1,c.min()/(len(th)-3)))*1.5     # 1.5: neighbouring points move together
        L_=np.exp(-.5*(c-c.min())/sc**2); cd=np.cumsum(L_)/L_.sum(); print('HATPI',L,len(th),'times',th.min().round(3),th.max().round(3),'middle %.3f (68%% %.3f to %.3f; 95%% %.3f to %.3f)'%(g[k],*[g[np.searchsorted(cd,z)] for z in (.16,.84,.025,.975)])); out.append(L_)
    np.savetxt('t2.csv',np.c_[tuple(out)],delimiter=',',header='t2,EPD,TFA',comments='',fmt='%.6g')
    np.savetxt('shape.csv',[[T1,D,t14,t23]],delimiter=',',header='t1,depth_mmag,t14_h,t23_h',comments='',fmt='%.5f')
