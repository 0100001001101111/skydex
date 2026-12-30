# exact place, depth and length of the second dip: ZTF g and r fitted alone and together; the same in shuffled data
from second import *
D=data(); Q=[]
for k in('ZTF g','ZTF r','ASAS-SN g'):
    t,f,e,g=D[k]; r=norm(t,f,g,15,(0,.52)); ok=np.isfinite(r); t,r,e=t[ok],r[ok],(e/f)[ok]; s=1.4826*np.median(abs(r-1)/e); sig=np.maximum(s,1)*e; good=abs(r-1)<np.where(abs(((t-T0)/P+.5)%1-.5)*P<.4,.6,5*sig+.02); Q.append((k,t[good],r[good],sig[good]))
X=np.arange(.07,.935,.005)
def scan(t,r,s): return np.array([dip(t,r,s,x) for x in X])
def boots(t,r,s,x,n=300):
    rng=np.random.default_rng(1); nt=np.floor(t); U=np.unique(nt); idx={u:np.where(nt==u)[0] for u in U}; o=[]
    for _ in range(n): k=np.concatenate([idx[u] for u in rng.choice(U,len(U))]); o.append([dip(t[k],r[k],s[k],y)[0] for y in x])
    return np.std(o,0)
al=[scan(*q[1:]) for q in Q]
for q,a in zip(Q,al):
    z=a[:,0]/a[:,1]; b=boots(*q[1:],(0.,.52)); d0,d2=dip(*q[1:],0.),dip(*q[1:],.52); far=abs(X-.52)>.045
    print('%-10s main %.4f +- %.4f | second at .52: %.4f +- %.4f (by nights) ratio %.3f | best place %.3f | largest elsewhere %.4f (%.1f sigma, here %.1f)'%(q[0],d0[0],b[0],d2[0],b[1],d2[0]/d0[0],X[z.argmax()],a[far][z[far].argmax(),0],z[far].max(),d2[0]/d2[1]))
    t,r=q[1],q[2]; h=((t-T0)/P-.52+.5)%1*P-.5*P; print('   around .52, days:',' '.join('%+.1f:%.4f'%(c,np.median(r[abs(h-c)<.1])) for c in np.arange(-1,1.05,.2)))
# common ratio: chi2 of place
c=sum(np.array([a[:,0]/a[:,1]]).clip(0)**2 for a in al[:2])[0]; j=c.argmax(); print('both ZTF bands: best phase %.3f, chi2 gain %.0f; range within 1 of the best %s; best elsewhere %.0f'%(X[j],c[j],X[c>c[j]-1],c[abs(X-.52)>.045].max()))
