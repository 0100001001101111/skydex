"""Own time and depth of every eclipse with data on both sides"""
from lcbase import *
D=pd.read_pickle('all.pkl'); D=D[(D.q==0)&(~D.sector.isin([17,20,23,47]))]; T0,P,ph=1706.955,28.9624522,.33106209; e=pd.read_csv('src/events.csv').set_index('halfcycle')
def shp(x,w,k): return np.exp(-(np.abs(x)/w)**k)
def fit(g,c0,w,k,grid=np.arange(-60,60.01,.25),deg=2,hp=True):
    m=(g.t.values-c0)*1440; c=np.median(np.diff(g.t))*1440; A=[np.ones(len(g))]+[(m/300)**i for i in range(1,deg+1)]
    if hp: A+=[(g[v]-g[v].median()).values/max(mad(g[v]),1e-9) for v in('cx','cy')]
    A=np.array(A).T; y=g.f.values/np.median(g.f); R=[]; Q,_=np.linalg.qr(A); yy=y-Q@(Q.T@y); os=np.linspace(-.45,.45,9)*c
    for z in grid: s=-np.mean([shp(m-z+o,w,k) for o in os],0); s=s-Q@(Q.T@s); d=(s@yy)/(s@s); R.append((((yy-d*s)**2).sum(),d))
    R=np.array(R); i=R[:,0].argmin(); s2=R[i,0]/max(1,len(g)-A.shape[1]-2); ch=(R[:,0]-R[i,0])/s2; j=slice(max(0,i-6),i+7); q=np.polyfit(grid[j]-grid[i],ch[j],2); return grid[i]-q[1]/2/q[0],q[0]**-.5,R[i,1],s2**.5,s2
def sel(s,n):
    c=T0+(n//2)*P+(n%2)*ph*P; g=D[(D.sector==s)&(np.abs(D.t-c)<.28)].sort_values('t'); m=(g.t-c)*1440
    if len(g)<20 or (m<-110).sum()<3 or (m>110).sum()<3 or (np.abs(m)<75).sum()<.9*150/(np.median(np.diff(g.t))*1440): return None
    return g,c
L=[(s,n,*r) for s in sorted(D.sector.unique()) for n in range(-2,140) if (r:=sel(s,n))]
if __name__=='__main__':
    # one shape for each kind, from the 200 s sectors
    B={}
    for k_ in(0,1):
        best=(9e9,)
        for w in np.arange(40,85,3.):
            for k in(2.,2.5,3.,3.5,4.):
                t=sum(fit(g,c,w,k,np.arange(-24,24.1,1.))[4]*1e8 for s,n,g,c in L if n%2==k_ and s>=56)
                if t<best[0]: best=(t,w,k)
        B[k_]=best[1:]; print('shape',k_,best)
    O=[]
    for s,n,g,c in L: r=fit(g,c,*B[n%2]); O.append((s,n,n%2,c+r[0]/1440,r[0],r[1],r[2],r[3],n in e.index))
    O=pd.DataFrame(O,columns='sector halfcycle secondary t shift err depth scatter used'.split()); O=O.merge(e[['t_mid_btjd','oc_min']].reset_index(),on='halfcycle',how='left'); O['minus_entry']=O['shift']-O.oc_min; O.round(5).to_csv('own.csv',index=False); print(len(O),'eclipses, own - entry: median %.2f spread %.2f'%(O.minus_entry.median(),mad(O.minus_entry.dropna()))); print(O[~O.used].drop(columns=['t_mid_btjd','oc_min','minus_entry']).round(4).to_string()); print(O[O.used].groupby(['secondary',O.sector<40]).agg(err=('err','median'),d=('minus_entry','median')))
