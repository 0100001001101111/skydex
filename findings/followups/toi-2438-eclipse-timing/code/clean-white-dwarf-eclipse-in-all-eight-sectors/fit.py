"""One clock and one eclipse shape for all eight sectors; errors by redrawing whole eclipses; rival periods; controls; Gaia against the clock"""
from times import *; from scipy.optimize import least_squares
E=[]   # single eclipses: sector, cycle, t, y, noise, exposure
for s in SEC[k]:
    t,y,n,ex=D[s]; c=np.round((t-t0)/(p/1440)); h=np.abs(dt(t,p,t0))<110
    for q in np.unique(c[h]):
        m=h&(c==q); d=dt(t[m],p,t0)
        if (np.abs(d)<25).sum()*ex<30 or (d<-25).sum()*ex<40 or (d>25).sum()*ex<40: continue
        E.append((s,int(q),t[m],y[m],n,ex))
print('single eclipses usable',len(E))
def res(a,L=E):
    o=[]
    for s,q,t,y,n,ex in L:
        d=(t-(t0+a[1]/1440+q*(p+a[0]*1e-3)/1440))*1440; x=ecl(d,a[2],abs(a[3])+.3,ex); A=np.c_[np.ones(len(d)),x,d/100]; r=np.linalg.lstsq(A,y,rcond=None)[0]; o.append(np.clip((y-A@r)/n,-5,5))
    return np.concatenate(o)
def go(L,x0=(0,0,37.,2.)): return least_squares(res,x0,args=(L,),diff_step=[.05,.05,.01,.1],x_scale=[1,1,1,1],max_nfev=15).x
a=go(E); rng=np.random.default_rng(1); B=np.array([go([E[i] for i in rng.integers(0,len(E),len(E))],a) for _ in range(24)])
P1=p+a[0]*1e-3; T1=t0+a[1]/1440; print('period %.6f +- %.6f min = %.7f d, mid-eclipse %.5f +- %.5f, length %.2f +- %.2f min, each edge %.1f +- %.1f min'%(P1,B[:,0].std()*1e-3,P1/1440,T1,B[:,1].std()/1440,a[2],B[:,2].std(),abs(a[3])+.3,B[:,3].std()),flush=True)
dep={}
for s,q,t,y,n,ex in E:
    d=(t-(T1+q*P1/1440))*1440; x=ecl(d,a[2],abs(a[3])+.3,ex); r=np.linalg.lstsq(np.c_[np.ones(len(d)),x,d/100],y,rcond=None)[0]; dep.setdefault(s,[]).append((q%2,-r[1]))
print('depth by sector (e/s)',{s:'%.1f+-%.1f'%(np.mean([v[1] for v in x]),np.std([v[1] for v in x])/len(x)**.5) for s,x in dep.items()}); al=[v for x in dep.values() for v in x]; e,o=[np.array([v[1] for v in al if v[0]==i]) for i in (0,1)]; print('even %.2f+-%.2f odd %.2f+-%.2f'%(e.mean(),e.std()/len(e)**.5,o.mean(),o.std()/len(o)**.5),'| every single eclipse deeper than 0:',sum(v[1]>0 for v in al),'of',len(al),'shallowest %.1f'%min(v[1] for v in al))
for name,pp in (('published',P1),('Gaia catalogue',PG),('half',P1/2)):
    v=[]
    for s in SEC[k]:
        t,y,n,ex=D[s]; b=0; y=np.clip(y,-6*n,6*n)
        for o in np.arange(0,pp,6.): x=ecl(dt(t,pp,T1+o/1440),a[2],2,ex); x=x-x.mean(); b=max(b,-(x*y).sum()/(x*x).sum()**.5/n)
        v.append(b)
    print('best dip per sector with free phase,',name,np.round(v,1))
for s in SEC[k]:
    z=np.load(f'own_4871_s{s}.npz'); t=z['t']; ex=D[s][3]; x=ecl(dt(t,P1,T1),a[2],2,ex); x=x-x.mean(); S=z['S']; n=1.4826*np.median(np.abs(S),0); v=-(x[:,None]*np.clip(S,-6*n,6*n)).sum(0)/(x*x).sum()**.5/n; x2=ecl(dt(t,P1,T1+P1/2880),a[2],2,ex); x2-=x2.mean(); y=S[:,0]; print('sector',s,'on the star %.1f, other places at most %.1f, half a cycle later %.2f +- %.2f e/s'%(v[0],v[1:].max(),-(x2*y).sum()/(x2*x2).sum(),n[0]/(x2*x2).sum()**.5))
g=gaia('4871'); d=dt(g[:,0],P1,T1); q=np.abs(d)<60; print('Gaia:',[(round(float(x),1),round(float(y),3),round(float(c),1)) for x,y,c in zip(d[q],g[q,1],g[q,0])]); 
import json; json.dump(dict(p=P1,t0=T1,w=float(a[2]),e=float(abs(a[3])+.3)),open('fit.json','w'))
out=np.abs(d)>25; m=out; ph=2*np.pi*d[m]/P1; A=np.c_[np.ones(m.sum()),np.cos(ph),np.sin(ph)]; y=-2.5*np.log10(g[m,1]); w=1/np.hypot(1.086*g[m,2]/g[m,1],.01)
for _ in range(3): c,_,_,_=np.linalg.lstsq(A*w[:,None],y*w,rcond=None); r=y-A@c; w=np.where(np.abs(r)<4*1.4826*np.median(np.abs(r)),w,0)
C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); print('Gaia G wave once per orbit: cos %.4f sin %.4f +- %.4f mag (cos<0: brighter at mid-eclipse), scatter outside eclipse %.3f mag'%(c[1],c[2],C[1,1]**.5,1.4826*np.median(np.abs(r))))
