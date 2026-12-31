"""Mid-times of the single eclipses, then: straight clock, light-travel orbit with free period, and orbits held at 328.6 and 248.4 days."""
import sys,numpy as np
from lc import load,flat
from who import trap,ph,P,T0,T14,T12
from scipy.optimize import least_squares
def times(kind,skip=()):
    t,y,s=load(kind); H=P/2; m=np.abs(ph(t,H,T0))*24<3.2; z=flat(t,y,s,m,.8); k=np.isfinite(z)&~np.isin(s,skip); t,z,s=t[k],z[k],s[k]; o=[]
    n=np.round((t-T0)/H).astype(int); x=(t-T0-n*H)*24; q=np.abs(x)<7; ex={u:np.median(np.diff(t[s==u])) for u in np.unique(s)}
    for e in np.unique(n[q]):
        i=q&(n==e); xx,zz=x[i],z[i]; 
        if i.sum()<14: continue
        dt=ex[s[i][0]]*24; 
        if (np.abs(xx)<2).sum()*dt<3 or (xx<-2.2).sum()*dt<1.5 or (xx>2.2).sum()*dt<1.5: continue
        sd=1.4826*np.median(np.abs(np.diff(zz)))/2**.5
        def res(p):
            X=xx[:,None]-p[0]+np.linspace(-.5,.5,5)*dt; S=trap(X,T14,T12).mean(1); A=np.c_[np.ones(len(xx)),xx,-S]; w=np.ones(len(xx))
            for _ in range(4): c=np.linalg.lstsq(A*w[:,None],zz*w,rcond=None)[0]; r=(zz-A@c)/sd; w=1/np.sqrt(1+(r/3)**2)
            return r*w,c
        g=np.arange(-1.6,1.61,.02); c2=np.array([(res([a])[0]**2).sum() for a in g]); j=c2.argmin(); 
        if j in(0,len(g)-1): continue
        w=np.exp(-.5*(c2-c2.min())*len(xx)/max(len(xx),1)); w/=w.sum(); m0=(w*g).sum(); er=np.sqrt((w*(g-m0)**2).sum()); d=res([g[j]])[1][2]
        o.append((e,s[i][0],T0+e*H+m0/24,er*60,d,(T0+e*H)))
    return np.array(o)
if __name__=='__main__':
    for kind in ('TARS','QLP'):
        O=times(kind); d=np.median(O[:,4]); k=(O[:,4]>.4*d)&(O[:,3]<25); O=O[k]; np.savetxt(f'times_{kind}.csv',O,delimiter=',',fmt='%.6f',header='number,sector,mid_btjd,error_min,depth,predicted'); e,s,tm,er=O[:,0],O[:,1],O[:,2],O[:,3]
        odd=(e%2)
        def lin(X): w=1/np.hypot(er,J); p=np.linalg.lstsq(X*w[:,None],tm*1440*w,rcond=None)[0]; r=tm*1440-X@p; return p,((r*w)**2).sum(),r
        J=0; X=np.c_[np.ones(len(e)),e,odd]; p,c,r=lin(X); print(kind,'eclipses',len(e),'median error %.1f min; straight clock chi2 %.0f, scatter %.1f min; second eclipse shift %.1f min'%(np.median(er),c,r.std(),p[2]))
        F=np.arange(1/1500,1/20,1/8/2600); R=[]
        for f in F: a=2*np.pi*f*(tm-2700); R.append(lin(np.c_[X,np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)])[1])
        R=np.array(R); v=R.copy()
        for _ in range(5): i=v.argmin(); print('   period %.1f d chi2 %.0f'%(1/F[i],v[i])); v[np.abs(F-F[i])<1/2600]=9e9
        for Q in (328.6,248.4): a=2*np.pi*(tm-2700)/Q; p,c,_=lin(np.c_[X,np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)]); print('   held %.1f d: chi2 %.0f, first wave %.1f min, second %.1f min'%(Q,c,np.hypot(*p[3:5]),np.hypot(*p[5:7])))
        for u in (14,15,80): print('   sector',u,'mean left over %.1f min'%r[s==u].mean() if (s==u).any() else 'none')
