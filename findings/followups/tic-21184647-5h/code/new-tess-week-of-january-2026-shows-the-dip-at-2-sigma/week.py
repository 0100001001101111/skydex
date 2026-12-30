"""The new week alone: depth against time offset, against 3000 random phases and periods; where the entry's script differs; expected result for a true dip; odd and even; period with and without the week"""
from own import *
S=1751; t0=T0-2457000
def pre(s,mode,P=None):   # fast linear fit: project the slow terms out once
    t,f,B,ok,c=series(s,mode); q=fit(t,f,B,ok,c,t0); A=B[ok]; Q,_=np.linalg.qr(A); r=f[ok]-Q@(Q.T@f[ok]); g=np.abs(r)<4*mad(r); A=A[g]; Q,R=np.linalg.qr(A); keep=np.abs(np.diag(R))>1e-8*np.abs(np.diag(R)).max(); Q=Q[:,keep]; T=t[ok][g]; y=f[ok][g]; y=y-Q@(Q.T@y); return T,y,Q,c,y.std()
def dep(D,T,P):
    t,y,Q,c,s=D; m=shape(t-T-np.round((t-T)/P)*P,c); m=m-Q@(Q.T@m); v=m@m; return -(m@y)/v,s/v**.5
rng=np.random.default_rng(1); d72=.0077
for mode in('pc0','pc3','pc8','wide'):
    D=pre(S,mode); a=dep(D,t0,P0); R=[]
    while len(R)<3000:
        P=rng.uniform(3.4,10)/24; T=t0+1590+rng.uniform(0,P); z=dep(D,T,P); R.append(z[0]/z[1])
    R=np.array(R); ph=np.array([dep(D,t0+u*P0,P0)[0] for u in np.arange(.1,.9,.005)])
    print(mode,'depth %.2f+-%.2f %% = %.1f sigma; %d of 3000 random periods and phases as strong (spread of their sigmas %.2f); same period, 160 other phases: %d as deep, scatter %.2f'%(100*a[0],100*a[1],a[0]/a[1],(R>=a[0]/a[1]).sum(),R.std(),(ph>=a[0]).sum(),100*ph.std()))
D=pre(S,'pc3'); print('offset in minutes and depth:',' '.join('%d:%.2f'%(k,100*dep(D,t0+k/1440,P0)[0]) for k in range(-50,51,5)))
c0=(1751,); n=np.round((D[0]-t0)/P0); dt=D[0]-t0-n*P0; print('dips covered',len(np.unique(n[np.abs(dt)<.005])),'of', int(n.max()-n.min()+1),'; first cycle number',int(n.min()),'time error of the prediction %.1f min'%(1440*np.hypot(.0007,4e-7*(n.min()))))
al={s:pre(s,'pc3') for s in(7,34,44,45,46,72,1751)}
def tot(P,T,ss): z=[dep(al[s],T,P) for s in ss]; w=[1/e**2 for _,e in z]; return sum(v*u for (v,_),u in zip(z,w))/sum(w),sum(w)**-.5
for ss in((7,34,44,45,46,72),(7,34,44,45,46,72,1751)):
    b=max(((lambda r:(r[0]/r[1],P,T,r[0]))(tot(P,T,ss)) for P in P0+np.arange(-20,21)*1e-7 for T in t0+np.arange(-6,7)*.0007)); print(len(ss),'sectors: strongest %.2f sigma at P %.7f, T0 %.4f, depth %.2f %%'%(b[0],b[1],b[2]+2457000,100*b[3]))
# entry's script on the new week with images of 200 s against 10-minute means
d=pd.read_csv('theirs/light_curve_s1751.csv'); t=d.bjd_tdb.values-2457000; print('entry script: points kept',len(t),'; own, averaged at the same times:'); 
T,y,Q,c,s=al[1751]; yy=np.array([y[np.abs(T-u)<.0035].mean() if (np.abs(T-u)<.0035).any() else np.nan for u in t]); k=np.isfinite(yy); print('   correlation of the two light curves %.2f; own depth on the same points %.2f %%'%(np.corrcoef(yy[k],d.flux.values[k]-1)[0,1],100*depth(t[k],1+yy[k],d.error.values[k],t0,P0,10/1440)[0]))
n=np.round((T-t0)/P0); x=(T-t0-n*P0)*1440; pd.DataFrame([(round(a+5,1),round(100*y[(x>=a)&(x<a+10)].mean(),3)) for a in range(-130,130,10)],columns=['min','pct']).to_csv('p_week.csv',index=False)
Z=[]
for s in(7,34,44,45,46,72): T,y,*_=al[s]; Z.append(np.c_[(T-t0-np.round((T-t0)/P0)*P0)*1440,y/y.std()**2,np.full(len(y),1/y.std()**2)])
Z=np.concatenate(Z); pd.DataFrame([(a+5,round(100*Z[(Z[:,0]>=a)&(Z[:,0]<a+10),1].sum()/Z[(Z[:,0]>=a)&(Z[:,0]<a+10),2].sum(),3)) for a in range(-130,130,10)],columns=['min','pct']).to_csv('p_old.csv',index=False)
