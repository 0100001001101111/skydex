"""python run1.py mode harps(0/1) tag [start.npz] : joint fit; steps are absolute, from the start values"""
import sys,time; from joint import *
SC=np.array([.3,.3,3,5,.01,.01,.3,.3,.0002,.01,.005,.005,.02,.02])
def run(mode,hp,p0,use=None,Y=None,rounds=10,SGh=.3,t1=None,quiet=True,lam=30.):
    p=p0.copy(); off=np.zeros(3); n=sum(len(d[1]) for j,d in enumerate(D) if use is None or use[j]); fr=list(range(14)) if mode==1 else list(range(12))
    if hp: th,vh=harps()
    def f(p,off,INF=1.):
        r=solve(p,mode,use=use,YY=Y,lam=lam)/INF
        if hp: r=np.r_[r,((vh-vel(p,th)-off[:,None])/SGh).ravel(),(off-off.mean())/.7]
        return r
    if hp: off[:]=np.median(vh-vel(p,th))
    INF=1.; r=f(p,off); mu=1e-3; c=r@r
    for it in range(rounds):
        J=[]
        for k in fr: q=p.copy(); q[k]+=SC[k]*.2; J.append((f(q,off,INF)-r)/.2)
        if hp:
            for k in range(3): o=off.copy(); o[k]+=.1; J.append((f(p,o,INF)-r)/.1)
        J=np.array(J).T; A=J.T@J; g=J.T@r; ok=False
        for _ in range(5):
            dq=-np.linalg.solve(A+mu*np.diag(np.diag(A)),g); q=p.copy(); q[fr]+=dq[:len(fr)]*SC[fr]; o=off+(dq[len(fr):] if hp else 0); rn=f(q,o,INF)
            if rn@rn<c: ok=True; mu/=10; break
            mu*=10
        if not ok: break
        dc=c-rn@rn; p,off,r,c=q,o,rn,rn@rn
        if not quiet: print('  step',it,'%.1f'%c,flush=True)
        if dc<.5: break
    red=(r[:n]**2).sum()/n; cov=np.linalg.inv(A)*red; e=np.zeros(14); C_=np.zeros((14,14)); s=SC[fr]; C_[np.ix_(fr,fr)]=cov[:len(fr),:len(fr)]*np.outer(s,s); return p,C_,c,red,off
NM='KA KBC Pout Tp ecosw esinw KB KC Pin T0 h k sB sC'.split()
if __name__=='__main__':
    mode,hp=int(sys.argv[1]),int(sys.argv[2]); p0=np.loadtxt(sys.argv[4]); t1=time.time()
    if len(sys.argv)>5: p0[9]+=p0[8]/2; p0[6],p0[7]=p0[7],p0[6]; p0[12],p0[13]=p0[13],p0[12]; p0[10:12]*=-1 if sys.argv[5]=='x' else 1
    if len(sys.argv)>5 and sys.argv[5]=='y': p0[12:14]=.45; p0[10:12]=0
    p,C_,c,red,off=run(mode,hp,p0); print('chi2 %.1f reduced %.3f, %.0f s'%(c,red,time.time()-t1))
    for n_,a,b in zip(NM,p,np.sqrt(np.diag(C_))): print('%6s %12.5f +- %.5f'%(n_,a,b))
    np.savez('fit_%s.npz'%sys.argv[3],p=p,cov=C_,off=off)
    th,vh=harps(); v=vel(p,th); d=vh-v; o=off[:,None] if hp else np.median(d); print('HARPS offset',np.round(off,2) if hp else round(o,2),'left over A B C'); print((d-o).round(2))
