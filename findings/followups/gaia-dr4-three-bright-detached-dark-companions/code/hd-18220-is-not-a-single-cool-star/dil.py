"""Extra flat light in the Gaia line spectrum: fit colour, metallicity, brightness of the giant AND a share of diluting light."""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('ca.py').read())
def model(M,X,y,k):
    C=np.linalg.lstsq(X,M,rcond=None)[0][:,k];y=y[k]
    # y ~ s*[C0 + dc C1 + dmh C2 + dM C3] + b*1  (b/(s+b) = share), linear in s, s*d.., b
    A=np.c_[C.T,np.ones(k.sum())];sc=np.r_[1,.03,.15,.5]
    # weak priors: colour +-0.03, metallicity +-0.3, brightness +-0.5
    pr=np.zeros((3,5));w=np.std(M-X@np.linalg.lstsq(X,M,rcond=None)[0])
    for i,s in enumerate((.03,.3,.5)):pr[i,i+1]=w/s*3
    p=np.linalg.lstsq(np.r_[A,pr],np.r_[y,np.zeros(3)],rcond=None)[0];return 100*p[4]/(p[0]+p[4]),p[1:4]/p[0]
for w in(.0,.05,.10):
  for name,k in(('all',(W>847.5)&(W<869)),('no calcium cores',(W>847.5)&(W<869)&(np.abs(W-850.035)>.15)&(np.abs(W-854.444)>.15)&(np.abs(W-866.452)>.15)),('blue half',(W>847.5)&(W<858)),('red half',(W>=858)&(W<869))):
    G=(lambda y:gaussian_filter1d(y,w/.025)) if w else (lambda y:y)
    nz=lambda y:G(y)/np.percentile(G(y)[k],90)
    M=np.array([nz(Y[i]) for i in tw]);z=[]
    # twin j as target: shift the design so that its catalogue values are zero
    for j in range(len(tw)):
        X2=np.delete(X,j,0).copy();X2[:,1:]-=X[j,1:];z.append(model(np.delete(M,j,0),X2,M[j],k)[0])
    t,q=model(M,X,nz(Y[T]),k);z=np.array(z)
    inj=[]
    for j in range(len(tw)):
        X2=np.delete(X,j,0).copy();X2[:,1:]-=X[j,1:];inj.append(model(np.delete(M,j,0),X2,nz(.97*Y[tw[j]]+.03),k)[0])
    print(f"smooth {w}, {name}: dilution twins {z.mean():+.1f}+-{z.std():.1f} %, 3% planted {np.mean(inj):+.1f}, target {t:+.1f} % (metal {.07+q[1]:+.2f}, colour shift {q[0]:+.3f}); UV-bright",[round(model(M,np.c_[X[:,0],X[:,1:]-np.array([L[i][0]-1.35,L[i][2]-.07,L[i][1]+.17])],nz(Y[i]),k)[0],1) for i in br])
