"""Orbit count in the two public light curves apart, and how safe the margin of the entry is: planted dips at each count in the entry's light."""
from count import *
def flat(t,y,dt=.75):
    y=y/np.median(y)-1; x=t-t[0]; kn=np.arange(0,x[-1]+dt,dt); A=np.clip(1-abs(x[:,None]-kn[None])/dt,0,None); k=np.ones(len(t),bool)
    for _ in range(8): S_=A[k]; c=np.linalg.solve(S_.T@S_+1e-6*np.eye(A.shape[1]),S_.T@y[k]); r=y-A@c; sd=1.4826*np.median(abs(r[k])); k=abs(r)<4*sd
    v=(r<4*sd)&(r>-5*sd); return t[v],1e6*(r[v]-r[v].mean()),1e6*np.std(r[v])
def pubs(kind):
    o=[]
    for c in('06','17'):
        try:
            d=fits.open('pub/%s%s.fits'%(kind,c))[1].data
            if kind=='ev': t,y=d['TIME'].astype(float),d['FLUX'].astype(float); g=np.isfinite(t+y)&((d['QUALITY']&(2**22+2**23+2**24+2**25-1-2**20))==0)
            else: t,y=d['T'].astype(float),d['FCOR'].astype(float); g=np.isfinite(t+y)&(d['MOVING']==0)
            o.append(flat(t[g],y[g]))
        except Exception as e: print(kind,c,'not usable',repr(e)[:80])
    return o
D0=theirs()
def fake2(a):
    k,s=a; o=[]; r=0
    for t,y,sd in D0: y2=shuf(t,y+100*shape(ph(t)),s+3000); T=T0+(0 if k==0 else CEN[k]/2); o.append((t,y2-100*shape(ph(t,CEN[k],T)),sd))
    c=counts(o); return k,c[0][0]-c[1][0],max(c,key=lambda q:c[q][0])
if __name__=='__main__':
    for kind in('ev','sff'):
        D=pubs(kind)
        if len(D)<2: continue
        c=counts(D); m=max(v[0] for v in c.values()); print({'ev':'EVEREST','sff':'K2SFF'}[kind],'scatter',[round(d[2]) for d in D],[(k,round(v[0],1),'%.0f ppm'%v[3]) for k,v in c.items()])
    with Pool(9) as p: R=p.map(fake2,[(k,s) for k in(0,1) for s in range(150)],chunksize=4)
    for k in(0,1): x=np.array([r[1] for r in R if r[0]==k]); print('planted at count %+d: gain(0)-gain(+1): middle %.1f, 5-95%% %.1f to %.1f; claimed count wins by 17.5 or more in %d of 150; right count is best in %d'%(k,np.median(x),*np.percentile(x,[5,95]),(x>=17.5).sum(),sum(r[2]==k for r in R if r[0]==k)))
