"""Own times, depths and widths of every Kepler eclipse, from 1-minute and 30-minute data"""
from kt import *
from multiprocessing import Pool
E0=pd.read_csv('src/eclipse_times.csv',comment='#'); K=E0[E0.source=='Kepler']; ent=dict(zip(K.epoch.astype(int),K.tc_bkjd)); eer=dict(zip(K.epoch.astype(int),K.tc_err_min))
S=load('slc'); L=load('llc'); EX={'s':.000681,'l':.020434}
# shape from the 1-minute stack, times of the entry only used to line eclipses up (then replaced by own times)
def stack(tt,D,ex):
    X=[];Y=[];Z=[]
    for n,tc in tt.items():
        m=abs(D[0]-tc)<WIN
        if m.sum()<1200: continue
        x=D[0][m]-tc; f=D[1][m]; o=abs(x)>.11; p=np.polyfit(x[o],f[o],2); X.append(x);Y.append(f/np.polyval(p,x));Z.append(D[2][m])
    x,y,z=map(np.concatenate,(X,Y,Z)); r=least_squares(lambda p:(y-1+model(x,0,*p,ex))/z,[.0112,.066,.06,.02],x_scale=[1e-4,1e-3,1e-2,1e-2]); return r.x,2*r.cost/len(x)
def one(a):
    n,c,par=a; D,ex=(S,EX['s']) if c=='s' else (L,EX['l']); tc=T0+n*P; m=abs(D[0]-tc)<WIN; i=abs(D[0]-tc)<.12; cad=EX[c]
    if m.sum()<.85*2*WIN/cad or i.sum()<.9*.24/cad: return None
    D=[q[m] for q in D]
    try:
        r,C,N,T,F,lin=local(*D,tc,par,ex)
        for _ in range(3):   # clip flares and jumps
            res=r.fun; k=abs(res)<4.5*1.48*np.median(abs(res)); 
            D2=[D[0][k],D[1][k],D[2][k]]; r,C,N,T,F,lin=local(*D2,tc,par,ex)
        s=max(1,np.sqrt(2*r.cost/(N-4))); rd=local(*D2,tc,par,ex,free=('d','w')); sd=np.sqrt(np.diag(rd[1]))*s
        # correlated noise: chi2 in 30-minute bins
        b=np.floor(T/.0204).astype(int); u,ix,ct=np.unique(b,return_inverse=True,return_counts=True); g=ct>=.7*ct.max(); z=np.bincount(ix,r.fun)[g]/np.sqrt(ct[g]); beta=max(1,np.sqrt((z**2).mean())/ (s if c=='s' else s))
        return dict(epoch=n,cad=c,tc=tc+r.x[0],err=C[0,0]**.5*s*beta*1440,chi=2*r.cost/N,beta=beta,depth=rd[0].x[1],derr=sd[1]*beta,width=rd[0].x[2],werr=sd[2]*beta)
    except Exception as ex_: return None
if __name__=='__main__':
    par,c=stack(ent,S,EX['s']); print('shape',par.round(5),'chi2/n',round(c,3))
    for it in range(2):
        with Pool(9) as p: R=[r for r in p.map(one,[(n,c,par) for n in range(-1,118) for c in 'sl'],chunksize=4) if r]
        R=pd.DataFrame(R)
        if it==0: g=R[(R.cad=='s')&(R.err<2)]; par,c=stack(dict(zip(g.epoch,g.tc)),S,EX['s']); print('shape again',par.round(5),round(c,3))
    R['oc']=(R.tc-T0-R.epoch*P)*1440; R['entry']=R.epoch.map(ent); R['entry_err']=R.epoch.map(eer); R.round(6).to_csv('times.csv',index=False)
    np.savetxt('shape.txt',par)
    for c in 'sl':
        q=R[R.cad==c]; d=(q.tc-q.entry).dropna()*1440; print(c,len(q),'eclipses,',q.entry.isna().sum(),'not in the entry; median error',q.err.median().round(2),'; minus entry median',d.median().round(2),'rms',(1.48*(d-d.median()).abs().median()).round(2),'max',d.abs().max().round(1))
    a=R[R.cad=='s'].set_index('epoch');b=R[R.cad=='l'].set_index('epoch'); d=((a.tc-b.tc)*1440).dropna(); print('1-min minus 30-min',d.median().round(3),d.std().round(3),len(d))
    print(a[['oc','err','beta','depth','derr','width','werr']].round(3).to_string())
