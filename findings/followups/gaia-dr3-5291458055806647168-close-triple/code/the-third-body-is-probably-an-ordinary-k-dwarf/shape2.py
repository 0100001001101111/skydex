"""Can the eclipse shape choose? Wider limits, measured or modelled eclipse dates, both years apart, and planted eclipses of each kind in the star's own noise."""
import numpy as np,shape as s
from shape import *
from cases import rad
B={'K':([rad(.40),0,0,.03,.03],[rad(.56),2,2,.10,.10]),'D':([rad(.60),0,0,.42,.42],[rad(.78),2,2,.58,.58])}
def two(A): r={k:fit(A,B[k]) for k in B}; return r['K'].x,r['D'].x,2*(r['K'].cost-r['D'].cost)
def binned(A):  # 0.008-day bins per eclipse to beat fast noise and use the scatter between eclipses
    o=[]; 
    for i in (0,1):
        for b in np.arange(-.2,.2,.008):
            q=A[(A[:,3]==i)&(A[:,0]>=b)&(A[:,0]<b+.008)]; w=1/q[:,2]**2; o.append([b+.004,np.average(q[:,1],weights=w),w.sum()**-.5,i,0])
    return np.array(o)
def job(a):
    kind,i,base,res=a; rs=np.random.default_rng(i); u=np.arange(len(res)//2); n=len(u); C=base.copy(); sh=rs.integers(0,n,2); C[:,1]=model(TR[kind],C[:,0],C[:,3])+np.r_[np.roll(res[:n],sh[0]),np.roll(res[n:],sh[1])]; return two(C)[2]
if __name__=='__main__':
    A=np.load('A.npy'); 

    for n,k in (('2023',A[:,4]<70),('2025',A[:,4]>70),('both',A[:,4]>0)):
        C=binned(A[k]); x,y,d=two(C); c=2*fit(C,B['K']).cost; print(n,'K fit',x.round(3),'chi2 %.0f for %d bins;'%(c,len(C)),'dark fit',y.round(3),'| chi2 of K minus dark %.1f'%d)
    TR={'K':x,'D':y}; res=C[:,1]-model(y,C[:,0],C[:,3]); f=np.sqrt(np.mean((res/C[:,2])**2)); print('scatter of bins %.2f x expected'%f)
    with PE(8) as ex: r={k:np.array(list(ex.map(job,[(k,i,C,res) for i in range(60)]))) for k in B}
    for k in B: print('planted',k,': chi2 difference median %.1f, 16-84%% %.1f to %.1f, share at least as high as seen %.2f'%(np.median(r[k]),*np.percentile(r[k],[16,84]),np.mean(r[k]>=d)))
