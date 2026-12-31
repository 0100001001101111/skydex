from spec import *
import sys
from multiprocessing import Pool
z=0*t; c0=fit([z],[1.])
def job(a):
    K1,K2,f=a; return a,c0-fit([K1*S0,-K2*S0],[1-f,f])
def one(a): 
    K,P1,ph=a; return a,c0-fit([K*shape(t,P1,ph)],[1.])
if __name__=='__main__':
    with Pool(9) as p:
        r=p.map(job,[(k1,k2,f) for f in (.15,.25,.33,.42,.5) for k1 in range(-4,15,2) for k2 in range(0,24,3)],chunksize=4)
        r.sort(key=lambda a:-a[1]); print('two stars, best:',[(a,round(b,1)) for a,b in r[:12]])
        for f in (.15,.25,.33,.42,.5): print(f,[(a,round(b,1)) for a,b in r if a[2]==f][:2])
        q=p.map(one,[(k,P,0.) for k in np.arange(0,6.1,.5)]); print('one star:',[(a[0],round(b,1)) for a,b in q])
        q=p.map(one,[(k,P,ph) for ph in np.arange(0,1,.05) for k in (1.5,2.5,3.5)]); print('one star, wrong phase (best of 3 swings):',[(round(ph,2),round(max(b for a,b in q if a[2]==ph))) for ph in np.arange(0,1,.05)])
    # free speed of each spectrum
    c,T=fit([z],[1.],full=True); v=z.copy()
    gr=np.arange(-12,12.1,.5)
    for it in range(4):
        X=[]
        for j,d in enumerate(D):
            y=d[2]-1; Q=QS[j]; L=[]
            for g in gr:
                m=interp(d[1]-g)@T; r_=y-m; r_=r_-Q@(Q.T@r_); L.append((r_@r_)/SG[j]**2)
            L=np.array(L); i=min(max(L.argmin(),1),len(gr)-2); a,b,c_=np.polyfit(gr[i-1:i+2],L[i-1:i+2],2); X.append((-b/2/a,a**-.5))
        X=np.array(X); v=X[:,0]-X[:,0].mean(); c1,T=fit([v],[1.],full=True)
    print('free speeds: gain %.1f for %d numbers'%(c0-c1,len(t)-1)); w=1/(X[:,1]**2+1); A=np.c_[np.ones(len(t)),S0]; Ci=np.linalg.inv((A*w[:,None]).T@A); p_=Ci@((A*w[:,None]).T@v); print('swing %.2f +- %.2f, scatter about it %.2f, typical error %.2f'%(p_[1],Ci[1,1]**.5,np.std(v-A@p_),np.median(X[:,1])))
    vb=pd.read_csv('gp/rvB.csv').set_index('transit_id').vbroad.reindex([d[6] for d in D]).values
    for a in np.c_[t,S0,v,X[:,1],vg,vb]: print(' '.join('%8.2f'%q for q in a))
