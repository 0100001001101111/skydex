"""One eclipse clock for TESS, Gaia and ZTF together. usage: python joint.py <star> ; every period within 1 minute of the entry's is tried (all cycle counts), then refined.
Model: in every eclipse the light drops by a fixed share for 'width' minutes, with edges of 'edge' minutes; share free per band and per TESS sector."""
import sys; from base import *; from scipy.optimize import minimize
C={'9893':(420.3340645,2941.5369589,[20,47,60]),'5185':(508.9715629,4328.1449483,[4,31,109])}
EXP={20:30,4:30,47:10,31:10,60:200/60,109:200/60}
def ecl(d,w,ed,ex=0):          # 1 inside, 0 outside, linear edges; exposure time averaged
    if ex<1: return np.clip((w/2+ed/2-np.abs(d))/ed,0,1)
    return np.mean([np.clip((w/2+ed/2-np.abs(d+x))/ed,0,1) for x in np.linspace(-ex/2,ex/2,9 if ex<15 else 25)],0)
def load(k):
    g=gaia(k); D=[('Gaia G',g[:,0],10**(-.4*g[:,1]),np.hypot(np.minimum(.92*g[:,2]*10**(-.4*g[:,1]),.1),.02),0)]
    t,m,e,f,c=ztf(k)
    for b in ('zg','zr'):
        q=f==b; F=10**(-.4*m[q]); D.append(('ZTF '+b,t[q],F,np.hypot(.92*e[q]*F,.03),.5))
    return D
def chi_pts(D,p,t0,w,ed):
    c=0
    for n,t,F,s,ex in D:
        x=ecl(dt(t,p,t0),w,ed); a=(x*(1-F)/s**2).sum(); b=(x*x/s**2).sum(); d=np.clip(a/b,0,1) if b>0 else 0; c+=(((F-1+d*x)/s)**2).sum()
    return c
def chi_tess(T,p,t0,w,ed,info=False):
    c=0; o=[]
    for s,(t,y) in T.items():
        d=dt(t,p,t0); q=np.abs(d)<60; x=ecl(d[q],w,ed,EXP[s]); Y=np.clip(y[q],-7,7); A=np.c_[np.ones(q.sum()),-x]; r=np.linalg.lstsq(A,Y,rcond=None)[0]
        if r[1]<0: r=np.array([Y.mean(),0])
        S=((Y-A@r)**2).sum(); N=((Y-Y.mean())**2).sum(); v=1.3; c+=(S-N)/v; o.append((s,round(float((N-S)/v)**.5,1)))
    return (c,o) if info else c
if __name__=='__main__':
    k=sys.argv[1]; p0,t0,secs=C[k]; T={s:tess(k,s) for s in secs}; D=load(k); base=sum((((F-1)/s)**2).sum() for n,t,F,s,e in D); tref=t0
    P=np.arange(p0-1,p0+1,4e-5)/1440; best=[]; W=[9,13,17]
    allt=np.concatenate([d[1] for d in D]); allF=np.concatenate([d[2] for d in D]); alls=np.concatenate([d[3] for d in D]); low=allF<.7; tl=allt[low]
    print(k,'faint points used:',low.sum(),'baseline chi2 %.0f for %d points'%(base,len(allt)))
    # stage 1: the faint points alone must share one 20-minute window. stage 2: full fit
    pre=[]
    for p in P:
        d=dt(tl,p,tl[0]); 
        if d.max()-d.min()<20: pre.append((p,(d.max()+d.min())/2/1440+tl[0]))
    print('periods tried',len(P),'that bring all faint points together',len(pre)); R=[]
    for p,c in pre:
        n=round((tref-c)/p); cc=c+n*p
        for w in W:
            for o in np.arange(-8,8.1,1): R.append((chi_pts(D,p,cc+o/1440,w,2)-base,p,cc+o/1440,w))
    R.sort(); keep={}; 
    for r in R[:20000]:
        if r[0]>R[0][0]+40: break
        c=r[0]+chi_tess(T,*r[1:],2); a=round((r[1]*1440-p0)/.004)
        if a not in keep or c<keep[a][0]: keep[a]=(c,)+r
    L=sorted(keep.values()); print('best solutions (total gain, points, period min, epoch, width)'); 
    for l in L[:8]: print('  %.0f %.0f %.5f %.5f %d'%(l[0],l[1],l[2]*1440,l[3],l[4]),chi_tess(T,l[2],l[3],l[4],2,True)[1])
    f=lambda a:chi_pts(D,p0/1440+a[0]*1e-3/1440,tref+a[1]/1440,a[2],abs(a[3])+.2)-base+chi_tess(T,p0/1440+a[0]*1e-3/1440,tref+a[1]/1440,a[2],abs(a[3])+.2)
    b=L[0]; x0=[(b[2]*1440-p0)*1e3,(b[3]-tref)*1440,b[4],2.]
    # sampler (random walk) for errors
    rng=np.random.default_rng(1); m=None
    for s in range(6):
        r=minimize(f,np.array(x0)+rng.normal(0,[.1,1,1,.5]),method='Nelder-Mead',options=dict(maxiter=300,xatol=1e-3,fatol=.05)); m=r if m is None or r.fun<m.fun else m
    x=m.x; fx=m.fun; ch=[]; st=np.array([.08,.5,.6,.6])
    for i in range(6000):
        y=x+rng.normal(size=4)*st*rng.choice([.3,1]); 
        if y[2]<3 or y[2]>40 or y[3]<0 or y[3]>12: ch.append(x); continue
        fy=f(y)
        if np.log(rng.random())<(fx-fy)/2: x,fx=y,fy
        ch.append(x)
    ch=np.array(ch[1000:]); n=np.arange(-14000,9000,50); p=p0+ch[:,0]*1e-3; s=np.array([np.std(ch[:,1]+j*ch[:,0]*1e-3) for j in n]); j=n[s.argmin()]
    print('fit: period %.6f +- %.6f min, epoch %.5f +- %.5f, width %.1f +- %.1f, edge %.1f +- %.1f min, gain %.0f'%(np.median(p),p.std(),tref+(np.median(ch[:,1]+j*ch[:,0]*1e-3)+j*p0)/1440,s.min()/1440,np.median(ch[:,2]),ch[:,2].std(),np.median(ch[:,3])+.2,ch[:,3].std(),m.fun))
    a=m.x; pp,tt=p0/1440+a[0]*1e-3/1440,tref+a[1]/1440; print('best',pp*1440,tt,a[2:],chi_tess(T,pp,tt,a[2],a[3]+.2,True)[1],'points gain %.0f'%(chi_pts(D,pp,tt,a[2],a[3]+.2)-base))
    for nme,t,F,s,e in D:
        d=dt(t,pp,tt); q=np.abs(d)<20; print('  ',nme,sorted((round(float(x),1),round(float(y),2)) for x,y in zip(d[q],F[q])))
    json_=dict(p=pp*1440,t0=tt,w=float(a[2]),edge=float(a[3]+.2)); import json; json.dump(json_,open(f'fit_{k}.json','w'))
