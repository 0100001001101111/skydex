"""All tests that read the sums of gp.py: python3 test.py kic flux. Depths in ppm at the centre of the dip; errors as the filter gives them."""
import sys,numpy as np
KIC,FL=sys.argv[1:3]; Z=np.load('d/%s_%s.npz'%(KIC,FL)); q,tc,N,D,n=[Z[k] for k in('q','tc','N','D','n')]; rng=np.random.default_rng(4)
C={'005544450':[('.01',4.2939203,2455662.1202069-2454833),('.02',6.93650854,133.98309)],'006198256':[('.01',3.5483014,2455692.2328903-2454833)]}[KIC]
QS=np.unique(q); FI={k:np.flatnonzero(q==k) for k in QS}
def dips(P,T0,L=1,drop=()):
    I=[]; M=[]
    for k in QS:
        f=FI[k]; m=np.arange(np.ceil((tc[f[0]]-T0)/P),np.floor((tc[f[-1]]-T0)/P)+1); i=np.round((T0+m*P-tc[f[0]])*48).astype(int); g=(i>=0)&(i<len(f)); I.append(f[i[g]]); M.append(m[g])
    I=np.concatenate(I); M=np.concatenate(M); g=n[I]>=5
    for p,t0 in drop: g&=np.abs((tc[I]-t0+p/2)%p-p/2)>.3
    return M[g].astype(int),q[I[g]],N[L][I[g]],D[L][I[g]]
def dep(a,b): return a.sum()/b.sum(),b.sum()**-.5
def groups(Q,a,b,G=((1,4),(5,8),(9,12),(13,17))): return np.array([dep(a[(Q>=g[0])&(Q<=g[1])],b[(Q>=g[0])&(Q<=g[1])]) for g in G])
def spread(G): w=G[:,1]**-2; m=(w*G[:,0]).sum()/w.sum(); return (w*(G[:,0]-m)**2).sum()
def first(Q,a,b): x,y=dep(a[Q<=4],b[Q<=4]),dep(a[Q>4],b[Q>4]); return (y[0]-x[0])/np.hypot(x[1],y[1])
for name,P,T0 in C:
    drop=[(p,t) for s,p,t in C if s!=name]; print('\n=== %s %s %s, %.5f d'%(KIC,FL,name,P))
    for L,l in enumerate((2.6,3.5,4.6)): M,Q,a,b=dips(P,T0,L,drop); d,e=dep(a,b); print('  length %.1f h: %d dips, %.0f +- %.0f ppm, %.1f sigma'%(l,len(M),d,e,d/e))
    M,Q,a,b=dips(P,T0,1,drop); d,e=dep(a,b); r=(a-d*b)/b**.5; print('  scatter of single dips %.2f errors; share above zero %.0f%%; without the strongest 5%%: %.1f sigma'%(r.std(),100*(a>0).mean(),(lambda k:a[k].sum()/b[k].sum()**.5)(np.argsort(a/b**.5)[:int(.95*len(a))])))
    print('  even %.0f +- %.0f, odd %.0f +- %.0f'%(*dep(a[M%2==0],b[M%2==0]),*dep(a[M%2==1],b[M%2==1])))
    G=groups(Q,a,b); print('  quarters 1-4, 5-8, 9-12, 13-17: '+', '.join('%.0f +- %.0f'%tuple(g) for g in G),'| spread chi2 %.1f for 3 | later minus first year %.1f sigma'%(spread(G),first(Q,a,b)))
    print('  by quarter: '+', '.join('Q%d %.0f+-%.0f'%(k,*dep(a[Q==k],b[Q==k])) for k in np.unique(Q) if (Q==k).sum()>2))
    print('  by place on the detector (quarter mod 4 = 1,2,3,0): '+', '.join('%.0f +- %.0f'%dep(a[Q%4==k],b[Q%4==k]) for k in(1,2,3,0)))
    # the same measurement at moments without a dip
    S=[];F=[];H=[]
    while len(S)<400:
        p=P*rng.uniform(.93,1.07); t=T0+rng.uniform(0,p); m,Q2,a2,b2=dips(p,t,1,[(pp,tt) for s,pp,tt in C])
        if len(m)<.4*len(M) or (Q2<=4).sum()<5: continue
        S.append(a2.sum()/b2.sum()**.5); F.append(first(Q2,a2,b2)); H.append(spread(groups(Q2,a2,b2)))
    S,F,H=map(np.array,(S,F,H)); print('  400 other clocks: mean %.2f, scatter %.2f, highest %.1f, lowest %.1f | first-year difference: scatter %.2f, as large as the real one (either sign) %d of 400 | spread as large %d of 400'%(S.mean(),S.std(),S.max(),S.min(),F.std(),(np.abs(F)>=abs(first(Q,a,b))).sum(),(H>=spread(G)).sum()))
    # clock from these sums; and per year
    dt=np.arange(-6,6.01,.5); X=np.array([[(lambda z:z[2].sum()/z[3].sum()**.5)(dips(P+s/24/300,T0+x/24,1,drop)) for x in dt] for s in np.arange(-3,3.1,.5)])
    j=np.unravel_index(X.argmax(),X.shape); print('  clock free: best %.1f sigma at %.1f h and %.1f h per 300 orbits from the entry'%(X.max(),dt[j[1]],np.arange(-3,3.1,.5)[j[0]]))
    for g in((1,4),(5,8),(9,12),(13,17)): 
        z=[]
        for x in dt: m,Q3,a3,b3=dips(P,T0+x/24,1,drop); k=(Q3>=g[0])&(Q3<=g[1]); z.append(a3[k].sum()/b3[k].sum()**.5)
        z=np.array(z); print('    quarters %d-%d: deepest %+.1f h, %.1f sigma (on the clock %.1f)'%(*g,dt[z.argmax()],z.max(),z[12]))
