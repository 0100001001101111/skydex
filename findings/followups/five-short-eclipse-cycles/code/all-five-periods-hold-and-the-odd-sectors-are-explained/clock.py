"""python clock.py <star>: (1) eclipse in each TESS sector at the published clock, with other phases and places as controls; half and double cycle;
(2) all cycle counts: TESS strength against Gaia; (3) one clock for both, with errors"""
import sys,glob,os; from base import *
k=sys.argv[1]; p0,t0,w=P[k],T0[k],max(WID[k],7); L={}
def cad(t): return np.median(np.diff(t))*1440
def ecl(d,w,ex=0,ed=2.):
    if ex<1: return np.clip((w/2+ed/2-np.abs(d))/ed,0,1)
    return np.mean([np.clip((w/2+ed/2-np.abs(d+x))/ed,0,1) for x in np.linspace(-ex/2,ex/2,5 if ex<15 else 13)],0)
for s in SEC[k]:
    f=f'own_{k}_s{s}.npz'
    if not os.path.exists(f): print('sector',s,'no light curve (blank)'); continue
    z=np.load(f); S=z['S']; n=1.4826*np.median(np.abs(S),0); t=z['t']; q=np.isfinite(t); 
    if n[0]<1.3 and s==96: print('sector',s,'blank, left out'); continue
    L[s]=(t,np.clip(S/n,-6,6),cad(t),n[0])
def st(s,p,c,j=0,sel=None,w=w):
    t,V,ex,n=L[s]; d=dt(t,p,c); x=ecl(d,w,ex); x=x-x.mean()
    if sel is not None: e=np.round((t-c)/p*1440)%2==sel; x=ecl(d,w,ex)*e; x=x-x.mean()
    return -(x*V[:,j]).sum(),(x*x).sum()
def sig(a): return a[0]/a[1]**.5
for s in L:
    a=st(s,p0,t0); rng=np.linspace(.1,.9,60); o=np.array([sig(st(s,p0,t0+q*p0/1440)) for q in rng]); pl=[sig(st(s,p0,t0,j)) for j in range(1,L[s][1].shape[1])]; h=st(s,p0,t0+p0/2880); e=[st(s,p0,t0,sel=i) for i in (0,1)]
    print('sector %d strength %.1f depth %.1f e/s | other phases best %.1f | other places best %.1f | half cycle later %.1f | even %.2f odd %.2f (depth, noise units, +- %.2f)'%(s,sig(a),a[0]/a[1]*L[s][3],o.max(),max(pl),sig(h),e[0][0]/e[0][1],e[1][0]/e[1][1],e[0][1]**-.5),flush=True)
g=gaia(k); tg,F,sg=g[:,0],g[:,1],np.hypot(g[:,2],.25)
def G(p,c,w=w):   # gain of an eclipse in Gaia: normal light 1, share in eclipse free
    x=ecl(dt(tg,p,c),w); a=(x*(1-F)/sg**2).sum(); b=(x*x/sg**2).sum(); return max(a,0)**2/b if b>0 else 0
def TT(p,c,w=w): a=np.array([st(s,p,c,w=w) for s in L]); return (np.maximum(a[:,0],0)**2/a[:,1]).sum()
tm=t0; R=[]
span=max(v[0][-1] for v in L.values())-min(v[0][0] for v in L.values()); step=p0*p0/1440/span   # one cycle more or less over all sectors
for m in np.arange(-3,3.01,.125):
    p=p0+m*step; v=max((TT(p,t0+o/1440),o) for o in np.arange(-24,25,4.)); u=max((G(p,t0+o/1440),o) for o in np.arange(-p0/2,p0/2,2.)); R.append((m,p,v[0]**.5,u[0]))
R=np.array(R); print('one more cycle over all TESS data changes the period by %.5f min'%step); a=np.argsort(-R[:,2]); print('TESS strength best %.1f at %+.2f cycles; best at more than half a cycle away %.1f'%(R[a[0],2],R[a[0],0],R[np.abs(R[:,0])>.5,2].max()))
f=lambda a:-(G(p0+a[0]*step,t0+a[1]/1440,a[2])+TT(p0+a[0]*step,t0+a[1]/1440,a[2]))
from scipy.optimize import minimize
b=min((minimize(f,[x,o,w0],method='Nelder-Mead',options=dict(maxiter=70,initial_simplex=[[x,o,w0],[x+.02,o,w0],[x,o+1,w0],[x,o,w0+1.5]])) for x,o,w0 in ((0,0,w),(0.02,-1,w+2))),key=lambda r:r.fun); x,o,wb=b.x
# error: curvature by scanning
def half(i,h):
    y=b.x.copy(); v=[]
    for q in (-2,-1,0,1,2): z=y.copy(); z[i]+=q*h; v.append(-f(z))
    c=np.polyfit(np.array([-2,-1,0,1,2])*h,v,2)[0]; return (1/max(-2*c*.5,1e-9))**.5/2**.5 if c<0 else np.nan
print('one clock: period %.6f min (+- %.6f), mid-eclipse %.5f (+- %.1f s), length %.1f min; entry %.6f %.5f; gain Gaia %.0f TESS %.0f'%(p0+x*step,half(0,.01)*step,t0+o/1440,half(1,.3)*60,wb,p0,t0,G(p0+x*step,t0+o/1440,wb),TT(p0+x*step,t0+o/1440,wb)))
pf,tf=p0+x*step,t0+o/1440; d=dt(tg,pf,tf); q=np.abs(d)<wb/2; print('Gaia readings in eclipse:',q.sum(),'expected by chance %.1f'%(len(tg)*wb/pf),'median light %.2f'%np.median(F[q]),'| outside median %.2f'%np.median(F[~q]),'| list',sorted((round(float(a),1),round(float(c),2)) for a,c in zip(d[q],F[q])))
rng=np.random.default_rng(3); gg=G(pf,tf,wb); nn=[max(G(pf,tf+a*pf/1440,wb) for a in [rng.random()]) for _ in range(5000)]; print('Gaia at 5000 random phases: best gain %.0f against %.0f'%(max(nn),gg)); np.savetxt(f'fold_{k}.csv',np.c_[d,F],fmt='%.2f',delimiter=',',header='minutes,light',comments='')
import json; json.dump(dict(p=pf,t0=tf,w=wb),open(f'fit_{k}.json','w'))
