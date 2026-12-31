"""Controls for the two-spectrum test. a) smoother spectra; b) wrong periods and phases for the second star; c) planted spectra of both kinds; d) leave spectra out."""
import sys,time
from sep import *
LM=3000.
KA_,KB_=(7,13,20),(20,35,50,70,90)
def best(DD,h):
    r=[]
    for Ko,Kb in ((16,14),(10,8)):
        for K in (KA_ if h=='A' else KB_): r.append((fit2(Ko*OU-(K*SI if h=='A' else 0),-Kb*OU-(K*SI if h=='B' else 0),LM,DD=DD)/SC,K,Ko))
    return min(r)
def null(i):
    g=np.random.default_rng(i); per=g.uniform(6,14); ph=g.uniform(0,2*np.pi); s=np.sin(2*np.pi*t/per+ph); return min(fit2(16*OU,-14*OU-K*s,LM) for K in (35,50))/SC
def plant(a):
    h,i=a; g=np.random.default_rng(100+i)
    if h=='A': v1,v2=12*OU-13*SI,-14*OU
    else: v1,v2=16*OU,-14*OU-45*SI
    c,T=fit2(v1,v2,LM,full=True); DD=[(d[0],d[1],1+interp(d[1]-v1[j])@T[:NG]+interp(d[1]-v2[j])@T[NG:]+g.normal(size=len(d[1]))*np.sqrt(SC/d[3]),d[3],d[4],d[5],d[6]) for j,d in enumerate(D)]; return h,best(DD,'A')[0]-best(DD,'B')[0]
def loo(j): u=np.ones(len(D),bool); u[j]=False; return (fit2(12*OU-13*SI,-14*OU,LM,use=u)-fit2(16*OU,-14*OU-45*SI,LM,use=u))/SC
if __name__=='__main__':
    t0=time.time(); S=[]
    with PE(9) as ex:
        A=best(D,'A'); B=best(D,'B'); print('smoother spectra: host B better by %.1f (A swing %d, B swing %d, outer %d)'%(A[0]-B[0],A[1],B[1],B[2]),flush=True)
        for K in (0,15,25,35,45,55,70,90): print('   B swing %d: %.1f'%(K,A[0]-fit2(16*OU,-14*OU-K*SI,LM)/SC),end='')
        print('\n   other phases, B swing 45, steps 0.1:',[round(A[0]-fit2(16*OU,-14*OU-45*np.sin(2*np.pi*((t-T0)/P-q)),LM)/SC) for q in np.arange(0,1,.1)],round(time.time()-t0),'s',flush=True)
        N=A[0]-np.array(list(ex.map(null,range(300)))); print('300 random periods and phases: median %.1f, 95%% %.1f, max %.1f'%(np.median(N),np.percentile(N,95),N.max()),round(time.time()-t0),'s',flush=True)
        o=list(ex.map(loo,range(len(D)))); print('one spectrum left out: B better by %.1f to %.1f'%(min(o),max(o)),flush=True)
        for h,d in ex.map(plant,[(h,i) for h in 'AB' for i in range(40)]): S.append((h,d))
        for h in 'AB': q=np.array([d for k,d in S if k==h]); print('planted host %s, 40 sets: B better by %.0f to %.0f, middle %.0f'%(h,q.min(),q.max(),np.median(q)))
