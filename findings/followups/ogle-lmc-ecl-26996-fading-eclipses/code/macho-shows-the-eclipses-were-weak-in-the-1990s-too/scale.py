"""Eclipse size in each block of years, as % of the size in a reference block. The shape is the fitted star model with the tilt held; one common shift in time allowed. Planted tests with flat blocks."""
import sys,numpy as np,geo as g
from scipy.optimize import least_squares
N=g.N; rf=dict([('01166',(2004.6,2009.6)),('26996',(2009.6,2012.6))])[N]; yr=1995.8+g.t/365.25; k0=(yr>rf[0])&(yr<rf[1])
B={'01166':(2001.6,2003.6,2004.6,2006.6,2009.6,2011.6,2012.6,2014.6,2017.6,2025),'26996':(1992.6,1995.6,1997.6,2001,2009.6,2011.6,2012.6,2014.6,2017.6,2025)}[N]
R=np.load(f'd/geo_{N}_lin.npy')[0,1:]; p0=np.r_[R[:7+g.n0],0]; tc=g.tilt(R[7+g.n0:],'lin',g.t[k0]).mean(); p0[-1]=tc
def fitshape():
    def res(v): p=p0.copy(); p[[0,2,3,4,5,6,-1]]=v; return np.r_[(g.y-g.model(p,'const',g.t,g.s))[k0]/g.er[k0],(v[5])/.1,v[3]]
    f=least_squares(res,p0[[0,2,3,4,5,6,-1]],loss='soft_l1',f_scale=2.5,x_scale=[.02,.1,.1,.2,.02,.03,.05]); p=p0.copy(); p[[0,2,3,4,5,6,-1]]=f.x; p[7:7+g.n0]=0; return p
P=fitshape()
def shape(t,d): q=P.copy(); q[0]+=d; return g.model(q,'const',t,np.zeros(len(t),int))
def amp(t,y,er,s,d):
    m=np.c_[shape(t,d),np.eye(g.n0)[s][:,np.bincount(s,minlength=g.n0)>0]]; w=1/er
    for _ in range(8): c=np.linalg.lstsq(m*w[:,None],y*w,rcond=None)[0]; r=(y-m@c)/er; w=1/er/np.sqrt(1+(r/2.5)**2)
    C=np.linalg.pinv((m*w[:,None]).T@(m*w[:,None])); return c[0],C[0,0]**.5,(2*2.5**2*(np.sqrt(1+(r/2.5)**2)-1)).sum()
if __name__=='__main__':
    print(N,'reference',rf,'largest dip %.3f'%shape(np.arange(6000,6000+g.S['P'],.005),0).max()); rng=np.random.default_rng(3)
    for a,b in zip(B[:-1],B[1:]):
        k=(yr>=a)&(yr<b)
        if k.sum()<15: continue
        t,y,er,s=g.t[k],g.y[k],g.er[k],g.s[k]; A,e,c=amp(t,y,er,s,0); sh=np.arange(-.04,.0401,.005)*g.S['P']; Q=[(amp(t,y,er,s,d)) for d in sh]; j=np.argmin([q[2] for q in Q])
        Z=[amp(t,y,er,s,d)[0] for d in np.r_[rng.uniform(.13,.35,40),]*g.S['P']]
        pl=[]
        for _ in range(20): u=rng.uniform(.13,.35)*g.S['P']; pl.append(amp(t,y+shape(t,u),er,s,u)[0])
        print('%.1f-%.1f n %d size %4.0f+-%2.0f%%, with free shift %4.0f%% at %+.2f h | wrong clock %4.0f+-%.0f%% | full eclipse planted: %4.0f+-%.0f%%'%(a,b,k.sum(),100*A,100*e,100*Q[j][0],24*sh[j],100*np.mean(Z),100*np.std(Z),100*np.mean(pl),100*np.std(pl)))
