"""Mid-times of both stars in every data set, against the entry's clock; new clocks (python3 clock.py)"""
import csv,sys,numpy as np
rng=np.random.default_rng(7); L=open('clock.txt','w')
def say(*x): print(*x); print(*x,file=L)
def lin(E,T,S): A=np.c_[np.ones(len(E)),E]; w=1/S; C=np.linalg.pinv(A*w[:,None]); c=C@(T*w); return c,np.sqrt((C@C.T).diagonal()),(((T-A@c)*w)**2).sum()
def gaia(s): R=[r for r in csv.DictReader(open('d/ep_%s.csv'%s)) if r['g_mag']]; f=np.array([float(r['g_flux']) for r in R]); return np.array([float(r['g_obs_time']) for r in R])+2455197.5,f/np.median(f)-1,np.hypot(1/np.array([float(r['g_flux_over_error']) for r in R]),.002)
def ztf(f): 
    T=[];F=[];S=[]
    for b in('zg','zr'):
        o={}; [o.setdefault(r['oid'],[]).append(r) for r in csv.DictReader(open(f)) if r['catflags']=='0' and r['filtercode']==b]
        for v in o.values():
            if len(v)>=20: m=np.array([float(r['mag']) for r in v]); x=10**(-.4*(m-np.median(m)))-1; T+=[float(r['hjd'])+.0008 for r in v]; F+=list(x); S+=[1.4826*np.median(np.abs(x))]*len(v)
    return np.array(T),np.array(F),np.array(S)
def sp(s,z): q=np.load('d/lc_%s_%s.npz'%(s,z)); y=q['y']; return q['t'],y,np.full(len(y),1.4826*np.median(np.abs(y-np.median(y))))
def run(name,P,T0,c0,w,g,sets,span):
    say('\n%s, entry clock %.6f d, %.3f'%(name,P,T0)); E=[];TT=[];SS=[]
    for n,(t,y,s) in sets.items():
        ok=np.abs(y)<6*np.median(s)+.03; t,y,s=t[ok],y[ok],s[ok]; X=np.arange(-span,span+1e-9,.0005 if span<.03 else .001)
        def prof(m):
            o=[]
            for x in X:
                p=((t[m]-T0)/P+.5-c0-x)%1-.5; k=np.abs(p)<.12; D=-np.clip((w+g/2-np.abs(p[k]))/g,0,1); W=s[m][k]**-2; y1=y[m][k]; A=np.c_[np.ones(k.sum()),D]; G=(A*W[:,None]).T@A; h=(A*W[:,None]).T@y1; c=np.linalg.solve(G,h) if np.linalg.det(G)>0 else np.zeros(2); o.append((c@h-(W*y1).sum()**2/W.sum()) if c[1]>0 else 0)
            return np.array(o)
        a=prof(np.arange(len(t))); x=X[a.argmax()]; cy=np.floor((t-T0)/P+.5).astype(int); u=np.unique(cy); b=[]
        for _ in range(50): m=np.concatenate([np.flatnonzero(cy==q) for q in rng.choice(u,len(u))]); b.append(X[prof(m).argmax()])
        e=max(1.4826*np.median(np.abs(np.array(b)-x)),.0005); d=np.abs(((t-T0)/P+.5-c0-x)%1-.5)<w; N=np.average(np.round((t[d]-T0)/P)); say('  %-14s middle %+.4f +- %.4f of an orbit (%+.2f +- %.2f h), gain %.1f, mean orbit %.0f'%(n,x+c0,e,(x+c0)*P*24,e*P*24,a.max()/2,N)); E.append(N); TT.append((x+c0)*P); SS.append(e*P)
    E,TT,SS=map(np.array,(E,TT,SS)); N0=np.round(np.average(E,weights=SS**-2)); c,e,chi=lin(E-N0,TT,SS); say('  new clock: period %.7f +- %.7f d, middle BJD %.4f +- %.4f; chi2 %.1f for %d; the entry period is off by %.1e d (%.1f errors)'%(P+c[1],e[1],T0+N0*P+c[0],e[0],chi,len(E)-2,-c[1],abs(c[1])/e[1])); say('  chi2 of the entry clock itself: %.1f for %d'%(((TT/SS)**2).sum(),len(E)))
    return P+c[1],T0+N0*P+c[0]
A='3317763731089139584'
run('Star A',1.466718,2460500.499,0,.034,.014,{'CoRoT 2009/10':sp('A','C'),'TESS 2018/19':sp('A','T6'),'TESS 2020/21':sp('A','T33'),'TESS 2024/25':sp('A','T87'),'Gaia 2014-20':gaia(A),'ZTF':ztf('d/ztfA.csv')},.06)
def wave(z): 
    t,y,s=sp('B',z); a=2*np.pi*1.254754*(t-2458000); M=np.c_[np.ones(len(t)),np.cos(a),np.sin(a)]; return t,y-M@np.linalg.lstsq(M,y,rcond=None)[0],s
run('Star B, main eclipse',7.058593,2460498.889,0,.0055,.005,{'CoRoT 2010':wave('C'),'TESS 2018/19':wave('T6'),'TESS 2020/21':wave('T33'),'TESS 2024/25':wave('T87')},.012)
