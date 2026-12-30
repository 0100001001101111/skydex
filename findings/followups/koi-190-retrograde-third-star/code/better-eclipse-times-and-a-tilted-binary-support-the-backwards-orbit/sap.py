"""Times from the raw (SAP) and cleaned (PDCSAP) light, 1-minute and 30-minute, with different baselines"""
from kt import *
from multiprocessing import Pool
par=np.loadtxt('shape.txt'); EX={'s':.000681,'l':.020434}
D={(c,k):load({'s':'slc','l':'llc'}[c],k+'_FLUX') for c in 'sl' for k in('SAP','PDCSAP')}
def one(a):
    n,c,k,deg,win=a; import kt; kt.WIN=win; T,F,E=D[c,k]; ex=EX[c]; tc=T0+n*P; m=abs(T-tc)<win; i=abs(T-tc)<.12
    if m.sum()<.8*2*win/ex or i.sum()<.85*.24/ex: return None
    d=[T[m],F[m],E[m]]
    for _ in range(3):
        r,C,N,t,f,lin=local(*d,tc,par,ex,deg=deg); kp=abs(r.fun)<4.5*1.48*np.median(abs(r.fun))
        if kp.all(): break
        d=[q[(np.isin(d[0],t[kp]))] for q in d]
    s=max(1,np.sqrt(2*r.cost/(N-deg-2))); b=np.floor(t/.0204).astype(int); u,ix,ct=np.unique(b,return_inverse=True,return_counts=True); g=ct>=.7*ct.max(); z=np.bincount(ix,r.fun)[g]/np.sqrt(ct[g]); beta=max(1,np.sqrt((z**2).mean())/s)
    rd,Cd=local(*d,tc,par,ex,deg=deg,free=('d','w'))[:2]; sd=np.sqrt(np.diag(Cd))*s*beta
    return dict(epoch=n,cad=c,flux=k,deg=deg,win=win,tc=tc+r.x[0],err=C[0,0]**.5*s*beta*1440,depth=rd.x[1],derr=sd[1],width=rd.x[2],werr=sd[2])
if __name__=='__main__':
    J=[(n,c,k,g,w) for n in range(-1,118) for c in 'sl' for k in('SAP','PDCSAP') for g,w in((2,.45),(3,.45),(2,.3),(3,.7))]
    with Pool(9) as p: R=pd.DataFrame([r for r in p.map(one,J,chunksize=8) if r])
    R['oc']=(R.tc-T0-R.epoch*P)*1440; R.round(6).to_csv('variants.csv',index=False)
    V=R.pivot_table(index='epoch',columns=['cad','flux','deg','win'],values='oc'); E0=pd.read_csv('src/eclipse_times.csv',comment='#'); K=E0[E0.source=='Kepler']; en=pd.Series(K.oc_min.values,K.epoch.astype(int))
    for k in V: 
        q=R[(R.cad==k[0])&(R.flux==k[1])&(R.deg==k[2])&(R.win==k[3])]; print(k,len(q),'err %.2f'%q.err.median(),'vs entry sd %.2f'%(V[k]-en).std(),'vs 1-min SAP(2,.45) sd %.2f'%(V[k]-V['s','SAP',2,.45]).std())
