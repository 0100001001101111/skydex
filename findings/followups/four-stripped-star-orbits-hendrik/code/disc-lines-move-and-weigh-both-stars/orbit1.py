"""orbit1.py: speed of the star in every visit (average spectrum from the other visits only), then the orbit, round and stretched, with redrawn visits; and the phase of the brightness wave."""
import sys,csv,numpy as np
from two import *
from boot import setup
from waves import gaia,rob
from multiprocessing import Pool
from scipy.optimize import least_squares
V=np.arange(-36,37,6.)
def go(a):
    s,i=a; F,x,H=setup(s); g=np.floor(F.t/2); keep=[k for k in range(len(F.D)) if g[k]!=g[i]]; A=Fit([F.D[k] for k in keep]); A.C=[F.C[k] for k in keep]; k2=x[3] if s!='TYC9028' else None
    _,c=A.cost(x[0]*H[keep],None if k2 is None else -k2*H[keep],True); t,wx,f,e,_,z=F.D[i]; r=f/F.C[i]-1-(0 if k2 is None else F.B(wx,-k2*H[i])@c[F.n:]); y=[]
    for v in V: b=F.B(wx,x[0]*H[i]+v)@c[:F.n]; X=np.c_[b,np.ones(len(wx)),z]/e[:,None]; y0=r/e; p=np.linalg.lstsq(X,y0,rcond=None)[0]; y.append(((y0-X@p)**2).sum())
    y=np.array(y); j=int(np.clip(y.argmin(),1,len(V)-2)); d=max(y[j-1]-2*y[j]+y[j+1],1e-6); return t,x[0]*H[i]+V[j]+3*(y[j-1]-y[j+1])/d,6/np.sqrt(d/2)*x[4]**.5
if __name__=='__main__':
    E={}
    for r in csv.DictReader(open('e_velocities.csv')): E.setdefault(r['star'],[]).append((float(r['mjd'])-56999.5,float(r['velocity_km_s']),float(r['error_km_s'])))
    for s,nm in zip(sys.argv[1:] or ['SS406','LS1324','TYC6558','TYC9028'],['SS 406','LS 1324','TYC 6558-2721-1','TYC 9028-1282-1']):
        x=np.load(f'x_{s}_all.npy'); n=len(load(s))
        with Pool(9) as p: R=np.array(p.map(go,[(s,i) for i in range(n)],chunksize=2))
        t,v,e=R.T; np.savetxt(f's_{s}.csv',R,delimiter=',',fmt='%.4f',header='btjd,velocity,error',comments='')
        def fit(t,v,e,ecc,w=None,x0=None):
            e=np.hypot(e,1.5); w=np.ones(len(t)) if w is None else w; tm=t.mean(); ph0=((tm/x[2]-x[1])%1)
            def m(p): return p[0]+p[1]*h(t-tm,p[2],p[3],*( (min(np.hypot(p[4],p[5]),.8),np.arctan2(p[5],p[4])) if ecc else (0,0)))
            S=[x0] if x0 is not None else [(0,x[0],x[2],-ph0,*a) for a in ((.02,0),(0,.1),(-.1,0),(0,-.1))]
            B=[least_squares(lambda p:np.sqrt(w)*(v-m(p))/e,a if ecc else a[:4],loss='soft_l1',f_scale=2.,x_scale=[5,5,.05,.02,.1,.1][:6 if ecc else 4]) for a in S]; b=min(B,key=lambda b:b.cost); return b,(v-m(b.x))/e
        c,rc=fit(t,v,e,False); q,rq=fit(t,v,e,True); g=np.floor(t/2); G=np.unique(g); rng=np.random.default_rng(1); BS=[]
        for _ in range(60): w=np.zeros(n); [w.__iadd__(g==u) for u in rng.choice(G,len(G))]; b,_=fit(t,v,e,True,w,tuple(q.x)); BS.append((b.x[1],b.x[2],np.hypot(b.x[4],b.x[5])))
        BC=[]
        for _ in range(60): w=np.zeros(n); [w.__iadd__(g==u) for u in rng.choice(G,len(G))]; b,_=fit(t,v,e,False,w,tuple(c.x)); BC.append((b.x[1],b.x[2]))
        a=np.array(E[nm]); ce,_=fit(*a.T,False); print(s,'visits',n,'| round: K %.1f+-%.1f P %.3f+-%.3f chi2 %.0f | stretched: K %.1f+-%.1f P %.3f+-%.3f e %.3f+-%.3f chi2 %.0f | mean error %.1f | same fit to the velocities of the entry: K %.1f P %.3f'%(c.x[1],np.std([b[0] for b in BC]),c.x[2],np.std([b[1] for b in BC]),2*c.cost,q.x[1],np.std([b[0] for b in BS]),q.x[2],np.std([b[1] for b in BS]),np.hypot(q.x[4],q.x[5]),np.std([b[2] for b in BS]),2*q.cost,e.mean(),ce.x[1],ce.x[2]),flush=True)
        for b,(tp,mg,_) in gaia('ep/EPOCH_PHOTOMETRY.'+N[s]).items():
            u=2*np.pi*((tp-t.mean())/c.x[2]-c.x[3]); p,sc,C,_=rob(np.c_[np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u),np.ones(len(tp))],mg); ang=np.degrees(np.arctan2(p[3],p[2])); print('    ',b,'half-orbit wave %.4f+-%.4f; faintest %.3f of an orbit after fastest recession (0.25 expected)'%(np.hypot(*p[2:4]),C[2,2]**.5,(ang/720)%.5),'| orbit wave: minima differ by %.4f'%(2*p[1]))
