"""Blind period search, single dips, odd and even dips, halves, shape, and the same search in the bright neighbour and in upside-down light."""
import numpy as np
from multiprocessing import Pool
from k2 import *
def box(t,r,P,W,step=.02):
    """best dip (sigma) over all start times for one period"""
    n=int(np.ceil(P/step)); b=((t%P)/P*n).astype(int)%n; s=np.bincount(b,r,n); c=np.bincount(b,minlength=n); m=max(1,int(round(W/step))); S=np.convolve(np.r_[s,s[:m-1]],np.ones(m),'valid'); N=np.convolve(np.r_[c,c[:m-1]],np.ones(m),'valid'); z=np.where(N>=6,-S/np.sqrt(np.maximum(N,1)),0); i=z.argmax(); return z[i],(i+m/2)*step
def series(kind):
    f=lc(BRIGHT) if kind=='bright' else lc(AP['main']); r,sd=clean(f); g=np.isfinite(r)&(abs(r)<6*sd); r=r-np.median(r[g]); return t[g],(-r if kind=='flip' else r)[g]/np.std(r[g])
Ps=1/np.arange(1/20.,1/1.,.0004)
def job(a): k,W,i=a; T,R=SR[k]; return [(box(T,R,P_,W),P_) for P_ in Ps[i::9]]
SR={k:series(k) for k in ('star','flip','bright')}
def hits(T,R,P,T0,W=.055): ph=((T-T0+P/2)%P)-P/2; i=abs(ph)<W/2; return -R[i].sum()/np.sqrt(max(1,i.sum()))
if __name__=='__main__':
    with Pool(9) as p:
        for k in SR:
            for W in (.06,):
                L=sorted(sum(p.map(job,[(k,W,i) for i in range(9)]),[]),key=lambda a:-a[0][0]); top=L[0]; far=[l for l in L if min(abs(l[1]/top[1]*m-1) for m in (1,2,.5,3,1/3,1.5,2/3))>.01][0]; print(k,'best %.1f sigma at %.4f d (start %.3f); next other period %.1f at %.3f'%(top[0][0],top[1],top[0][1],far[0][0],far[1])); 
                if k=='star': PB=top[1]
    T,R=SR['star']; f=np.median(lc(AP['main'])); r,sd=clean(lc(AP['main']),intr()); 
    G=[(hits(T,R,a,b),a,b) for a in np.arange(2.42,2.4355,.0002) for b in T0+np.arange(-.06,.061,.004)]; m=max(G); print('fine: %.1f sigma, period %.4f, time %.4f'%m)
    for nm,g in (('first half',T<T.mean()),('second half',T>=T.mean())): m=max((hits(T[g],R[g],a,b),a,b) for a in np.arange(2.41,2.446,.0005) for b in T0+(0 if nm[0]=='f' else round((T.mean()+20-T0)/P)*P)+np.arange(-.08,.081,.005)); print(nm,'%.1f sigma P %.4f'%m[:2])
    x=np.array([hits(T,R,P,T0+s) for s in np.arange(.06,P-.06,.01)]); print('same period, %d other start times: largest %.1f'%(len(x),x.max()))
    n=np.round((t-T0)/P).astype(int); o=[]
    for c in np.unique(n):
        i=(n==c)&(abs(t-T0-c*P)<.026)&np.isfinite(r)&(abs(r)<6*sd)
        if i.sum(): o.append((c,-r[i].mean()/f*100,sd/f*100/np.sqrt(i.sum()),i.sum()))
    o=np.array(o); w=1/o[:,2]**2; mu=(w*o[:,1]).sum()/w.sum(); print('single dips:',len(o),'mean %.3f%%, chi2 about equal depth %.1f for %d'%(mu,(w*(o[:,1]-mu)**2).sum(),len(o)-1),'positive',(o[:,1]>0).sum()); print(o[:,1].round(2))
    for nm,g in (('even',o[:,0]%2==0),('odd',o[:,0]%2==1)): print(nm,'%.3f +- %.3f'%((w*o[:,1])[g].sum()/w[g].sum(),w[g].sum()**-.5))
    # scatter test at other phases
    c2=[]
    for s in np.arange(.08,P-.08,.03):
        q_=[(-r[i].mean()/f*100,sd/f*100/np.sqrt(i.sum())) for c in np.unique(n) for i in [(abs(t-T0-s-c*P)<.026)&np.isfinite(r)&(abs(r)<6*sd)] if i.sum()]; q_=np.array(q_); w_=1/q_[:,1]**2; m_=(w_*q_[:,0]).sum()/w_.sum(); c2.append((w_*(q_[:,0]-m_)**2).sum()/(len(q_)-1))
    print('scatter of single dips / expected: real %.2f, %d other phases: middle %.2f, share as large %.2f'%((w*(o[:,1]-mu)**2).sum()/(len(o)-1),len(c2),np.median(c2),np.mean(np.array(c2)>=(w*(o[:,1]-mu)**2).sum()/(len(o)-1))))
    ph=((t-T0+P/2)%P)-P/2; g=np.isfinite(r)&(abs(r)<6*sd); e=np.arange(-.13,.131,.0133); out=open('p_dip.csv','w'); out.write('x,y\n')
    for a,b in zip(e[:-1],e[1:]):
        i=g&(ph>=a)&(ph<b); out.write('%.2f,%.3f\n'%((a+b)*12,100*r[i].mean()/f)) if i.sum()>3 else None
    i=g&(abs(ph-P/2+P*(ph>0)*0)<.025)|g&(abs(abs(ph)-P/2)<.025); print('halfway: %.3f +- %.3f%%'%(-100*r[i].mean()/f,100*sd/f/np.sqrt(i.sum())))
