"""(1) best fit to Gaia+ZTF for every cycle count within 0.5 minutes of the period; (2) mid-eclipse from our own TESS light curves alone; (3) fake faint points: how often would random times fit one clock?"""
import sys,json; from joint import *
SE={'9893':(20,47,60),'5185':(31,109)}
for k in sys.argv[1:]:
    f=json.load(open(f'fit_{k}.json')); p0,t0,w,ed=f['p'],f['t0'],f['w'],f['edge']; D=load(k); base=sum((((F-1)/s)**2).sum() for n,t,F,s,e in D)
    t=np.concatenate([d[1] for d in D]); F=np.concatenate([d[2] for d in D]); tl=t[F<.7]; print(k,'faint points',len(tl))
    T={s:(lambda z:(z['t'],np.clip(z['S'][:,0]/(1.4826*np.median(np.abs(z['S'][:,0]))),-6,6)))(np.load(f'own_{k}_s{s}.npz')) for s in SE[k]}
    P=np.arange(p0-.5,p0+.5,1e-4)/1440
    def bestT(p):       # strength of the TESS dip with the period fixed, best phase within +-20 min of the clock in the last sector
        b=(0,0)
        for o in np.arange(-20,21,4):
            a=0
            for s,(x,y) in T.items(): d=dt(x,p,t0+o/1440); g=ecl(d,w,ed,EXP[s]); q=(g*y).sum()/(g*g).sum()**.5; a+=min(q,0)**2
            if a>b[0]: b=(a,o)
        return b
    V=[bestT(p)[0]**.5 for p in P[::4]]; Q=P[::4]*1440; V=np.array(V); i=V.argmax(); al=[(round(float(Q[j]),4),round(float(V[j]),1)) for j in range(1,len(V)-1) if V[j]>V[j-1] and V[j]>=V[j+1] and V[j]>.55*V.max()]; print('TESS alone, period peaks:',al)
    # joint: TESS strength of clocks on which all faint points fall within the eclipse
    n=0; J=[]
    for p in P:
        d=dt(tl,p,tl[0]); 
        if d.max()-d.min()<w: n+=1; J.append((p*1440,bestT(p)[0]**.5))
    J=np.array(J); far=J[np.abs(J[:,0]-p0)>.01]; print('periods where all faint points share one eclipse',n,'best TESS strength near the clock %.1f, elsewhere %.1f'%(J[np.abs(J[:,0]-p0)<=.01,1].max(),far[:,1].max() if len(far) else 0))
    o=np.arange(-12,12.1,.25); c=np.zeros(len(o))
    for i,x0 in enumerate(o):
        for s,(x,y) in T.items(): g=ecl(dt(x,p0/1440,t0+x0/1440),w,ed,EXP[s]); c[i]+=min((g*y).sum(),0)**2/(g*g).sum()
    ok=o[c>c.max()-1]; print('TESS alone, mid-eclipse %.2f min (%.2f to %.2f) after the clock, strength %.1f'%(o[c.argmax()],ok.min(),ok.max(),c.max()**.5))
    rng=np.random.default_rng(5); q=np.array([np.all(np.abs(dt(rng.choice(t,len(tl),replace=False),p0/1440,t0))<w/2) for _ in range(20000)]); print('random visits that all hit the eclipse: %d of 20000; share of time in eclipse %.3f'%(q.sum(),w/p0))
