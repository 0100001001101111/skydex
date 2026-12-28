"""TIC 295882857: is there a bend? A plain dip shape (two equal-width sloped dips half a cycle apart) is fitted to all sectors at once.
Free: start, period, both depths, and one extra shift of the 2021 season (= bend). chi2 uses the star's own slow noise. Also: one shift per sector, and planted bends."""
import sys,csv,numpy as np,scipy.sparse as sp
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import least_squares
from gt import C,cov,bin30
import cut,ecl
P0=2.4553246
def tr(x,w,g=.35):return np.clip((1-abs(x)/(w/2))/g,0,1)      # x days from centre, full width w, sloped part g
def shp(t,T0,P,w):
    a=((t-T0)/P+.5)%1-.5;b=((t-T0)/P)%1-.5;return tr(a*P,w),tr(b*P,w)
def data(src,rad,w0=1.):
    O=cut.lcs('b',C['b']['S'],rad,w0) if src=='cut' else ecl.lc(C['b']['tic']);return [(s,*bin30(t,y)) for s,t,y in O]
def white(O,mod=None):
    R=[]
    for i,(s,t,y) in enumerate(O):
        r=y-(mod[i] if mod else 0);L=np.linalg.cholesky(cov(t,r-r.mean()));R.append(sp.csr_matrix(np.tril(np.triu(np.linalg.inv(L),-160))))     # nearly empty far from the diagonal
    return R
def lin(O,W,sh,P,w):      # sh = arrival shift per sector (days) against 2321.94 + n P ; depths and one level per sector solved
    n=len(O);A=[];Y=[]
    for i,(s,t,y) in enumerate(O):
        a,b=shp(t,2321.94+sh[i],P,w);Z=np.zeros((len(t),n+2));Z[:,0]=-a;Z[:,1]=-b;Z[:,2+i]=1;A.append(W[i]@Z);Y.append(W[i]@y)
    A,Y=np.concatenate(A),np.concatenate(Y);p=np.linalg.lstsq(A,Y,rcond=None)[0];return Y-A@p,p
sea=lambda O:np.array([s in(37,38) for s,_,_ in O],float)
def fitb(O,W,bend,w=None,x0=(0,0,.2)):     # x= T0 shift, period change*300, width
    b=None
    for s in(-.012,-.004,.004,.012):
        for q in (-.01,0,.01):
            f=lambda x:lin(O,W,x[0]+bend*sea(O),P0+x[1]/300,np.clip(x[2],.08,.6))[0]
            c=np.sum(f((s,q,.2))**2)
            if b is None or c<b[0]:b=(c,(s,q,.2))
    r=least_squares(f,b[1],x_scale=(.003,.003,.02),diff_step=1e-2,max_nfev=12);return 2*r.cost,r.x
def prof(O,W,B):
    return np.array([fitb(O,W,b/1440)[0] for b in B])
def job(a):
    kind,src,rad,w0,seed,plant=a;O=data(src,rad,w0);W=white(O)
    for _ in range(2):
        c,x=fitb(O,W,0.);p=lin(O,W,x[0]+0*sea(O),P0+x[1]/300,x[2])[1];mod=[-(p[0]*shp(t,2321.94+x[0],P0+x[1]/300,x[2])[0]+p[1]*shp(t,2321.94+x[0],P0+x[1]/300,x[2])[1]) for s,t,y in O];W=white(O,mod)
    if kind=='plant':
        rng=np.random.default_rng(seed);O2=[]
        for (s,t,y),m in zip(O,mod):
            sf=x[0]+plant/1440*(s in(37,38));u=shp(t,2321.94+sf,P0+x[1]/300,x[2]);O2.append((s,t,-(p[0]*u[0]+p[1]*u[1])+np.roll((y-m)[::-1],rng.integers(len(t)))))
        O=O2
    B=np.arange(-28,28.1,4.) if kind=='real' else np.arange(-24,24.1,6.);v=prof(O,W,B);j=int(np.clip(v.argmin(),2,len(B)-3));q=np.polyfit(B[j-2:j+3]-B[j],v[j-2:j+3],2);best=B[j]-q[1]/2/q[0];err=1/np.sqrt(abs(q[0]));sec=[]
    if kind=='real':
        c,x=fitb(O,W,best/1440)
        g=np.arange(-36,36.1,1.5)/1440
        for i in range(len(O)):
            vv=np.array([np.sum(lin([O[i]],[W[i]],[x[0]+d],P0+x[1]/300,x[2])[0]**2) for d in g]);k=int(np.clip(vv.argmin(),3,len(g)-4));z=np.polyfit(g[k-3:k+4],vv[k-3:k+4],2);sec.append((O[i][0],-z[1]/2/z[0]*1440,1440/np.sqrt(abs(z[0])),vv.min()))
    return a,best,err,v,x,p[:2],sec
if __name__=='__main__':
    J=[('real','cut',2.3,1.,0,0),('real','cut',1.6,1.,0,0),('real','qlp',0,1.,0,0),('real','cut',2.3,1.5,0,0)]+[('plant','cut',2.3,1.,s,b) for b in(0,-9) for s in range(9)]
    with Pool(8) as p:Z=p.map(job,J,chunksize=1)
    for a,best,err,v,x,p,sec in Z[:4]:print(a[1:4],'bend %.1f +- %.1f min; chi2 no bend - best %.1f, at -9.1 min - best %.1f | period %.6f width %.3f d depths %.0f/%.0f'%(best,err,v[7]-v.min(),np.interp(-9.1,np.arange(-28,28.1,4),v)-v.min(),P0+x[1]/300,x[2],*p),'\n   sector shifts against steady clock',['S%d %+.1f+-%.1f'%s[:3] for s in sec])
    for b in(0,-9):
        q=np.array([(z[1],z[2]) for z in Z[4:] if z[0][5]==b]);print('planted bend %d: found mean %.1f, scatter %.1f, stated error %.1f'%(b,q[:,0].mean(),q[:,0].std(ddof=1),np.median(q[:,1])),q[:,0].round(1).tolist())
