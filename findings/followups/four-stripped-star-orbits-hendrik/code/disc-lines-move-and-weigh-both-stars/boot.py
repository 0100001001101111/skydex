"""boot.py: speed K2 of the companion's lines, with redrawn visits, single calcium lines, halves of the data, and artificial data with a known K2."""
import sys,numpy as np
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from two import *
GR=np.arange(-20,81,5.); LN={'8498':8498.02,'8542':8542.09,'8662':8662.14}
def blocks(F,x,k2,ys):
    """normal equations of every visit; ys: list of flux sets (real, artificial)"""
    H=h(F.t,x[2],x[1]); N=[];b=[];yy=[]
    for i,(t,wx,f,e,_,z) in enumerate(F.D):
        w=F.W[i]/e*F.C[i]; from scipy.sparse import hstack
        A=hstack([F.B(wx,x[0]*H[i]),F.B(wx,-k2*H[i])]).multiply(w[:,None]).tocsr(); N.append((A.T@A).toarray()); Y=np.array([(y[i]-F.C[i])/e*F.W[i] for y in ys]); b.append(A.T@Y.T); yy.append((Y**2).sum(1))
    return np.array(N),np.array(b),np.array(yy)
def solveN(N,b,yy):
    N=N.copy(); N[np.diag_indices(len(N))]+=1e-2*np.median(np.diag(N)[np.diag(N)>0])+1e-6; c=cho_solve(cho_factor(N),b); return yy-b@c
def par(y):
    j=int(np.clip(np.argmin(y),1,len(GR)-2)); a,b,c=y[j-1:j+2]; d=a-2*b+c; return GR[j]+(5*.5*(a-c)/d if d>0 else 0)
def setup(s):
    x=np.load(f'x_{s}_all.npy'); D=load(s,'all'); F=Fit(D); F.W=[np.ones(len(d[1])) for d in D]; H=h(F.t,x[2],x[1])
    for _ in range(3): F.cont(x[0]*H,-x[3]*H)
    return F,x,H
def job(a):
    s,k2,what=a; F,x,H=setup(s); g=np.floor(F.t/2); G=np.unique(g); n=len(F.D); real=[d[2] for d in F.D]; ys=[real]
    if what!='all':
        for i,d in enumerate(F.D): F.W[i]=(abs(np.exp(d[1])-LN[what])<13)*1.
        N,b,yy=blocks(F,x,k2,ys); return s,k2,what,[solveN(N.sum(0),b[:,:,0].sum(0),yy[:,0].sum())]
    _,c=F.cost(x[0]*H,-x[3]*H,True); PL=(0.,x[3]); rng=np.random.default_rng(5); 
    for K in PL:   # artificial data: same lines, companion moving with K, random noise
        for q in range(12): ys.append([ (1+F.B(d[1],x[0]*H[i])@c[:F.n]+F.B(d[1],-K*H[i])@c[F.n:])*F.C[i]+rng.normal(size=len(d[1]))*d[3]*x[4]**.5 for i,d in enumerate(F.D)])
    N,b,yy=blocks(F,x,k2,ys); O=[solveN(N.sum(0),b[:,:,j].sum(0),yy[:,j].sum()) for j in range(len(ys))]
    r=np.random.default_rng(1)
    for q in range(40): w=np.zeros(n); [w.__iadd__(g==u) for u in r.choice(G,len(G))]; O.append(solveN(np.tensordot(w,N,1),w@b[:,:,0],w@yy[:,0]))
    for m in(F.t<np.median(F.t),F.t>=np.median(F.t)): O.append(solveN(N[m].sum(0),b[m][:,:,0].sum(0),yy[m,0].sum()))
    return s,k2,what,O
if __name__=='__main__':
    SS=sys.argv[1:] or ['SS406','LS1324','TYC6558']
    J=[(s,k,w) for w in('all',*LN) for s in SS for k in GR]
    with Pool(9) as p: R=p.map(job,J,chunksize=1)
    for s in SS:
        x=np.load(f'x_{s}_all.npy'); Y=np.array([[r[3] for r in R if r[0]==s and r[2]=='all' and r[1]==k][0] for k in GR])/x[4]; K=par(Y[:,0]); B=np.array([par(Y[:,j]) for j in range(25,65)]); P0=[par(Y[:,j]) for j in range(1,13)]; P1=[par(Y[:,j]) for j in range(13,25)]
        L={w:np.array([[r[3][0] for r in R if r[0]==s and r[2]==w and r[1]==k][0] for k in GR])/x[4] for w in LN}
        print(s,'K1 %.1f | K2 %.1f, redrawn visits %.1f (16-84%% %.1f to %.1f; %d of 40 at or below 0)'%(x[0],K,np.median(B),*np.percentile(B,[16,84]),(B<=0).sum()),'| standing still costs %.0f'%(np.interp(0,GR,Y[:,0])-Y[:,0].min()),'| halves %.0f %.0f'%(par(Y[:,65]),par(Y[:,66])),'| single lines',{w:(round(par(y),1),'cost of 0: %.0f'%(np.interp(0,GR,y)-y.min())) for w,y in L.items()},'\n    planted 0: found %.1f +- %.1f; planted %.1f: found %.1f +- %.1f'%(np.mean(P0),np.std(P0),x[3],np.mean(P1),np.std(P1)),flush=True)
        q=B/x[0]; M=1.036e-7*x[2]*(x[0]+B)**2; k=B>0; print('    companion/star mass ratio %.1f (%.1f-%.1f); masses x sin3i: star %.2f (%.2f-%.2f) companion %.1f (%.1f-%.1f)'%(x[0]/K,*np.percentile(x[0]/np.clip(B,1,None),[16,84]),1.036e-7*x[2]*(x[0]+K)**2*K,*np.percentile(M*B,[16,84]),1.036e-7*x[2]*(x[0]+K)**2*x[0],*np.percentile(M*x[0],[16,84])),flush=True)
        np.save(f'b_{s}.npy',B)
