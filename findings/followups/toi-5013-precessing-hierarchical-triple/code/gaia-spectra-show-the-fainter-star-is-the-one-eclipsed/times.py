"""Own eclipse times: one shape per season (from the stacked eclipse), moved in time; then the light-time test again."""
from lc import *
from sign import z as zz,n as ne,lin
import speeds as Q
L=pd.read_pickle('lc.pkl'); L=L[L.s!=96]; A=events(L,half=.3,inn=.1); OE=pd.read_csv('ent/toi5013_timing_oc.csv')
def shape(u,d,h=.035,w=.022): return -d*np.clip((h+w-np.abs(u))/w,0,1)
o=[]; g=np.arange(-.09,.0901,.002)
for m in np.unique(A[:,3]):
    q=A[A[:,3]==m]; y=season(q[0,4]); d={2019:.0018,2021:.0036,2023:.0065,2025:.0088,2026:.0105}[y]; k=q[:,2]*1
    X=[]
    for s in g: S=shape(q[:,0]-s,1.); w=1/k**2; a=np.clip((w*S*q[:,1]).sum()/(w*S*S).sum(),.5*d,1.6*d); X.append((w*(q[:,1]-a*S)**2).sum())
    X=np.array(X); i=X.argmin(); 
    if 1<i<len(g)-2 and X[[0,-1]].min()-X[i]>9: c=np.polyfit(g[i-2:i+3],X[i-2:i+3],2); o.append((m,T0+m*P-c[1]/2/c[0],max(c[0],1e2)**-.5,y))
o=np.array(o); T=o[:,1]; S=np.hypot(o[:,2],.004); E=2*np.pi*(T-Q.Tp)/Q.Po; M=E.copy()
for _ in range(30): E=M+Q.e*np.sin(E)
f=2*np.arctan2(np.sqrt(1+Q.e)*np.sin(E/2),np.sqrt(1-Q.e)*np.cos(E/2)); z=(1-Q.e*np.cos(E))*np.sin(f+Q.w)*.73995/.781412*.99558*499.005/86400
print(len(o),'own eclipse times, seasons',np.unique(o[:,3],return_counts=True)); j=np.intersect1d(o[:,0],OE.epoch); d=np.array([T[o[:,0]==a][0]-(OE.t_mid_bjd[OE.epoch==a].iloc[0]-2457000) for a in j])*1440; print('own minus entry: middle %.1f min, scatter %.1f min, %d common'%(np.median(d),1.4826*np.median(abs(d-np.median(d))),len(d)))
for it in range(3):
    B=np.c_[np.ones(len(T)),o[:,0],z]; W=1/S; C=np.linalg.inv((B*W[:,None]).T@(B*W[:,None])); p=C@((B*W[:,None]).T@(T*W)); r=(T-B@p)/S; S=S*np.where(abs(r)>4,3,1)
B0=B[:,:2]; p0=np.linalg.lstsq(B0*W[:,None],T*W,rcond=None)[0]; print('straight line chi2 %.1f, with light time %.1f; size %.2f +- %.2f of the bright star\'s own'%((((T-B0@p0)*W)**2).sum(),(r**2).sum(),p[2],C[2,2]**.5*max(1,np.sqrt((r**2).mean()))))
