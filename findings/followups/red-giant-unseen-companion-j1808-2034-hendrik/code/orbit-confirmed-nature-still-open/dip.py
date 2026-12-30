# is there a short dip when the companion passes in front of the giant? smooth wave (4 harmonics) plus a dip 7% of an orbit wide, at 40 places of the orbit; the same in the control giants
import csv,os,numpy as np
from multiprocessing import Pool
from waves import gaia,ztf,fit,off,rob,S
def dips(D,P,T0,nh=4,places=np.arange(40)/40,wid=.035):
    R=[]
    for c in places:   # all bands share one dip depth; the smooth wave is free in each band
        N=0;Y=0
        for b,(t,m,f) in D.items():
            ph=((t-T0)/P)%1; d=abs((ph-c+.5)%1-.5); x=np.clip((wid+.012-d)/.024,0,1)
            if (x>.5).sum()<3: continue
            X=np.c_[np.array([h(2*np.pi*k*ph) for k in range(1,nh+1) for h in(np.cos,np.sin)]).T,off((t,m,f))]; p,s,_,r=rob(X,m); u=1/(1+(r/3/s)**2); W=np.sqrt(u)/s; Q,_=np.linalg.qr(X*W[:,None]); g=x*W; g=g-Q@(Q.T@g); y=m*W; y=y-Q@(Q.T@y); N+=g@g; Y+=g@y
        R.append((Y/N,N**-.5) if N else (np.nan,np.nan))
    return np.array(R)
def mins(D,P):  # times of the two minima from the double wave
    b='g' if 'g' in D else 'zr'; t,m,f=D[b]; w=2*np.pi*t/P; p=rob(np.c_[np.cos(2*w),np.sin(2*w),np.cos(w),np.sin(w),off((t,m,f))],m)[0]; T=np.arctan2(p[1],p[0])/4/np.pi*P; a=2*np.pi*T/P; return T if p[2]*np.cos(a)+p[3]*np.sin(a)>0 else T+P/2   # the deeper minimum first
def one(r):
    O=[]
    for k,f,l in(('gaia',f"gp/{r['id']}.csv",gaia),('ztf',f"zt/{r['id']}.csv",ztf)):
        if not os.path.exists(f): continue
        try:
            D=l(f); q=fit(D,float(r['P'])); P=q['P']; a=q['rp' if k=='gaia' else 'zr']
            if a[0]<.05 or a[0]/a[1]<15: continue
            d=dips(D,P,mins(D,P),places=[0,.5]); O.append((k,r['name'],a[0],*d.ravel()))
        except Exception as e: pass
    return O
if __name__=='__main__':
    for lab,D,P in(('Gaia',gaia('ep/EPOCH_PHOTOMETRY.'+S),52.068),('ZTF',ztf('zt/target.csv'),52.0786)):
        T=mins(D,P)
        for nh in(3,4,5): d=dips(D,P,T,nh); o=np.delete(d[:,0],[0,1,39,19,20,21]); print(lab,'smooth waves %d | dip with companion in front %.4f+-%.4f, behind %.4f+-%.4f | elsewhere scatter %.4f largest %.4f'%(nh,*d[0],*d[20],np.nanstd(o),np.nanmax(o)))
        for b in D: d=dips({b:D[b]},P,T,4,[0,.5]); print('    ',b,'front %.4f+-%.4f behind %.4f+-%.4f'%tuple(d.ravel()))
    with Pool(9) as p: R=[o for a in p.map(one,list(csv.DictReader(open('controls.csv')))) for o in a]
    for k in('gaia','ztf'):
        X=np.array([o[3:] for o in R if o[0]==k and max(o[4],o[6])<.012],float); A=np.array([o[2] for o in R if o[0]==k and max(o[4],o[6])<.012]); v=np.r_[X[:,0]]; print('controls',k,len(X),'dip at deeper minimum: middle %.4f scatter %.4f, 5-95%% %.4f to %.4f, median error %.4f; at the other minimum middle %.4f'%(np.median(v),1.4826*np.median(abs(v-np.median(v))),*np.percentile(v,[5,95]),np.median(X[:,1]),np.median(X[:,2])),'| list',np.sort(v).round(3).tolist())
