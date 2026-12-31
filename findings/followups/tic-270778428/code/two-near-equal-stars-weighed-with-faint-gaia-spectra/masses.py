"""TIC 270778428: speeds and masses of both stars from 59 stacked Gaia spectra, errors by redrawing spectra, wrong clocks, simulated spectra.
Star A = hidden in the short eclipse (moves +KA*s), star B = hidden in the long one (moves -KB*s). Wavelengths in vacuum, sun's frame as given."""
import sys,numpy as np
from multiprocessing import Pool
import lines as L
from tess import P
EC,ES=-.0741,.321; E0=np.hypot(EC,ES); D=L.load(); t=np.array([d[0] for d in D]); W=22; KS=np.arange(0,100,4.); GA=np.arange(-60,13,4.); g=L.g
def prep(U,s,KS=KS,GA=GA):  # per spectrum terms for all speeds
    X=np.array([u[2] for u in U]); M=np.array([u[3] for u in U]); n=np.arange(len(U))[:,None]; ix=lambda v:np.clip((v-g[0])/4,0,len(g)-1).round().astype(int); o=[]
    for ga in GA: a=ix(ga+s[:,None]*KS); b=ix(ga-s[:,None]*KS); o.append((X[n,a],M[n,a,a],X[n,b],M[n,b,b],M[n[:,:,None],a[:,:,None],b[:,None,:]]))
    return o
def best(o,w,KS=KS,GA=GA,full=False):
    Z=np.zeros((len(GA),len(KS),len(KS)))
    for j,(xa,ma,xb,mb,mab) in enumerate(o):
        xa,ma,xb,mb=(np.tensordot(w,q,1) for q in (xa,ma,xb,mb)); c=np.tensordot(w,mab,1); d=ma[:,None]*mb-c**2; ok=d>1e-3*ma[:,None]*mb; d=np.where(ok,d,1); A=(xa[:,None]*mb-xb*c)/d; B=(xb*ma[:,None]-xa[:,None]*c)/d; one=np.maximum(np.where(xa>0,xa**2/ma,0)[:,None],np.where(xb>0,xb**2/mb,0)[None]); Z[j]=np.where(ok&(A>0)&(B>0),A*xa[:,None]+B*xb,one)
    i=np.unravel_index(Z.argmax(),Z.shape); y=Z[i[0]]; f=lambda q,k:0 if k in(0,len(q)-1) else .5*(q[k-1]-q[k+1])/(q[k-1]-2*q[k]+q[k+1]-1e-9); a=KS[i[1]]+(KS[1]-KS[0])*f(y[:,i[2]],i[1]); b=KS[i[2]]+(KS[1]-KS[0])*f(y[i[1]],i[2]); zero=Z[:,0,0].max(); return (Z.max(),a,b,GA[i[0]],zero)+((Z,) if full else ())
def mass(a,b,e=E0): q=1.0361e-7*(1-e*e)**1.5*(a+b)**2*P; return q*b,q*a     # M_A ~ K_B
s0=L.shape(t,EC,ES)
def clock(c): return best(prep(UU,L.shape(t,EC,ES,c)),one)
def boot(k): r=np.random.default_rng(k); return best(OO,np.bincount(r.integers(0,len(t),len(t)),minlength=len(t)).astype(float))
def sim(a):
    k,ka,kb,da,db=a; r=np.random.default_rng(k); DD=[]
    for (tt,bc,x),s in zip(D,s0):
        w=x[:,0]; y=x[:,1]/np.median(x[:,1]); e=1.4826*np.median(np.abs(np.diff(y)))/1.41; DD.append((tt,bc,np.c_[w,1-da*L.tem(w,-28+ka*s,W)-db*L.tem(w,-28-kb*s,W)+r.normal(0,e,len(w)),x[:,2]]))
    return best(prep(L.curves(DD,W),s0),one)
one=np.ones(len(t)); UU=L.curves(D,W); OO=prep(UU,s0)
if __name__=='__main__':
    r=best(OO,one,full=True); Z=r[5]; print('best: gain %.0f, K_A %.1f K_B %.1f km/s, system %.0f; no motion %.0f'%r[:5]); print('only one star moving and visible: %.0f (A) %.0f (B)'%tuple(max((np.where(q[j].sum(0)>0,q[j].sum(0)**2/q[j+1].sum(0),0)).max() for q in OO) for j in (0,2)))
    m=mass(r[1],r[2]); print('masses A %.2f B %.2f Suns'%m)
    with Pool(9) as p:
        b=np.array(p.map(boot,range(300),chunksize=5)); M=np.array([mass(x[1],x[2]) for x in b]); q=lambda v:'%.2f (%.2f to %.2f)'%tuple(np.percentile(v,(50,16,84))); print('redrawn spectra: K_A',q(b[:,1]),'K_B',q(b[:,2]),'sum',q(b[:,1]+b[:,2]),'M_A',q(M[:,0]),'M_B',q(M[:,1]),'M_A+M_B',q(M.sum(1)),'ratio M_B/M_A',q(M[:,1]/M[:,0]),'system',q(b[:,3]))
        c=np.arange(0,100)/100; v=np.array(p.map(clock,c,chunksize=2)); G=v[:,0]-v[:,4]; print('gain over no motion on 100 clocks (steps of 1%):',G.round(0).astype(int).tolist()); print('best clock at %.2f; clocks more than 5%% off: largest %.0f, real %.0f'%(c[G.argmax()],G[5:96].max(),G[0]))
        for nm,a in (('twins 60/50',(60,50,.55,.55)),('one visible star 55, dark partner',(55,0,1.0,0)),('two stars at rest',(0,0,.55,.55))):
            x=np.array(p.map(sim,[(k,*a) for k in range(60)],chunksize=2)); print('simulated %s: K_A %.1f +- %.1f, K_B %.1f +- %.1f, gain over no motion %.0f +- %.0f'%(nm,x[:,1].mean(),x[:,1].std(),x[:,2].mean(),x[:,2].std(),(x[:,0]-x[:,4]).mean(),(x[:,0]-x[:,4]).std()))
    # for the plot: strength of calcium lines along the speed axis, spectra shifted to star A and star B
    v=np.arange(-240,241,8.)
    for nm,sg,K in (('a',1,r[1]),('b',-1,r[2])):
        z=[sum(np.interp(x+r[3]+sg*K*s,g,u[2]) for u,s in zip(UU,s0))/sum(np.interp(x+r[3]+sg*K*s,g,np.diag(u[3])) for u,s in zip(UU,s0)) for x in v]; np.savetxt('p_%s.csv'%nm,np.c_[v,z],delimiter=',',header='x,y',comments='',fmt='%.4f')
