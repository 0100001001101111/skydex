"""Eclipse times per sector. Shape = mean folded light curve of all sectors (iterated); each sector: chi2 against shift, with the star's own slow noise in the covariance.
Tests: planted shifts in time-reversed leftovers; primary and secondary eclipse separately; other aperture; QLP."""
import sys,csv,numpy as np
from multiprocessing import Pool
from scipy.linalg import toeplitz,cho_factor,cho_solve
from scipy.optimize import minimize_scalar
import cut,ecl
C={'a':dict(P=.982891,S=(14,15,41,55,75,82),tic='99313842',du=.1),'b':dict(P=2.4553246,S=(10,11,37,38,64,65),tic='295882857',du=.2)}
def cov(t,r):
    dt=np.median(np.diff(t));i=np.round((t-t[0])/dt).astype(int);n=i[-1]+1;g=np.zeros(n);w=np.zeros(n);g[i]=r;w[i]=1;m=int(1.2/dt);F=2**int(np.ceil(np.log2(2*n)));a=np.fft.irfft(abs(np.fft.rfft(g,F))**2)[:n];b=np.fft.irfft(abs(np.fft.rfft(w,F))**2)[:n];c=np.zeros(n);c[:m]=a[:m]/np.maximum(b[:m],1)*(.5+.5*np.cos(np.pi*np.arange(m)/m));p=np.fft.rfft(np.r_[c,0,c[:0:-1]]).real;c=np.fft.irfft(np.maximum(p,.02*np.median(p[p>0])))[:n];K=c[abs(i[:,None]-i[None])];K[np.diag_indices(len(t))]*=1.03
    return K
def bin30(t,y):
    if np.median(np.diff(t))>.015:return t,y
    i=np.floor(t*48);u,j=np.unique(i,return_inverse=True);m=np.bincount(j);k=m>=2;return (np.bincount(j,t)/m)[k],(np.bincount(j,y)/m)[k]
def tmpl(O,P,T0,sh,n=90):
    ph=np.concatenate([((t-T0-s)/P)%1 for (k,t,y),s in zip(O,sh)]);y=np.concatenate([a[2] for a in O]);w=np.concatenate([np.full(len(a[1]),1/np.var(a[2])) for a in O]);b=(ph*n).astype(int)%n;m=np.bincount(b,w*y,n)/np.bincount(b,w,n);x=(np.arange(n)+.5)/n;return np.r_[x-1,x,x+1],np.r_[m,m,m]
def chi(t,y,L,X,M,P,T0,s,mask=None):
    m=np.interp(((t-T0-s)/P)%1,X,M)
    A=np.c_[np.ones(len(t)),m] if mask is None else np.c_[np.ones(len(t)),np.where(mask(((t-T0-s)/P)%1),m,0),np.where(mask(((t-T0-s)/P)%1),0,m)]
    W=cho_solve(L,A);p=np.linalg.solve(A.T@W,W.T@y);r=y-A@p;return r@cho_solve(L,r),p
def shift(t,y,L,X,M,P,T0,s0,h=.03,mask=None):
    g=np.arange(-h,h+1e-9,.0015)+s0;v=np.array([chi(t,y,L,X,M,P,T0,s,mask)[0] for s in g]);j=int(np.clip(v.argmin(),4,len(g)-5));q=np.polyfit(g[j-4:j+5]-g[j],v[j-4:j+5],2);s=g[j]-q[1]/2/q[0];return s,1/np.sqrt(max(q[0],1e-9)),v.min(),v
def run(a):
    k,src,rad,rev=a;c=C[k];P=c['P'];O=cut.lcs(k,c['S'],rad) if src=='cut' else ecl.lc(c['tic']);O=[(s,*bin30(t,y)) for s,t,y in O]
    j=2;v,ph=ecl.bls(O[j][1],O[j][2],P,c['du']);m=O[j][1].mean();T0=m+((ph-(m/P)%1)%1)*P;sh=np.zeros(len(O));Ls=None
    for it in range(4):
        X,M=tmpl(O,P,T0,sh) if it else tmpl([O[j]],P,T0,[0]);R=[]
        for i,(s,t,y) in enumerate(O):
            r=y-np.interp(((t-T0-sh[i])/P)%1,X,M) if it else y;L=cho_factor(cov(t,r-r.mean()));R.append((L,shift(t,y,L,X,M,P,T0,sh[i],.045 if it<2 else .012)))
        sh=np.array([x[1][0] for x in R])
    out=[]
    rng=np.random.default_rng(3)
    for i,(s,t,y) in enumerate(O):
        L,(s1,e,ch,_)=R[i];p=chi(t,y,L,X,M,P,T0,s1)[1];E=np.round((t.mean()-T0-s1)/P)
        deep=X[len(X)//3:2*len(X)//3][M[len(X)//3:2*len(X)//3].argmin()];q=[]
        for w in(0,1):     # each eclipse alone: the other one's shape stays at the joint shift
            f=lambda ph,w=w:(abs((ph-deep+.5)%1-.5)<.25)==(w==0)
            m0=np.interp(((t-T0-s1)/P)%1,X,M);k_=f(((t-T0-s1)/P)%1);y2=y-np.where(k_,0,m0)*p[1];X2,M2=X,np.where(f(X%1),M,0.);u=shift(t,y2,L,X2,M2,P,T0,s1);q+=[u[0]-s1,u[1]]
        pl=[]
        if rev:
            res=(y-np.interp(((t-T0-s1)/P)%1,X,M)*p[1])
            for n in range(12):
                d=rng.uniform(-.008,.008);z=np.interp(((t-T0-s1-d)/P)%1,X,M)*p[1]+np.roll(res[::-1],rng.integers(len(t)));pl.append((shift(t,z,L,X,M,P,T0,s1)[0]-s1-d)/e)
        out.append((s,E,T0+E*P+s1,e,p[1],ch,len(t),*q,pl))
    return a,T0,P,out,(X,M)
if __name__=='__main__':
    J=[(k,'cut',2.3,True) for k in 'ab']+[(k,'cut',1.6,False) for k in 'ab']+[(k,'qlp',0,False) for k in 'ab']
    with Pool(6) as p:Z=p.map(run,J,chunksize=1)
    for a,T0,P,out,(X,M) in Z:
        print(a[:3],'depths %.0f / %.0f ppm'%(-M.min(),-min(M[n] for n in range(len(X)) if .25<(X[n]-X[M.argmin()])%1<.75)))
        for o in out:print('  S%d cycle %d time %.5f +- %.0f s | off steady clock %+.1f min | dip size x%.2f | chi2 %.0f/%d | main alone %+.1f+-%.1f, second alone %+.1f+-%.1f min | planted: mean %+.2f spread %.2f'%(*o[:3],o[3]*86400,(o[2]-T0-o[1]*P)*1440,*o[4:7],*[v*1440 for v in o[7:11]],np.mean(o[11]) if o[11] else 0,np.std(o[11]) if o[11] else 0))
        w=csv.writer(open(f'gt_{a[0]}_{a[1]}_{a[2]}.csv','w'));w.writerow('sector cycle time error main_shift main_err second_shift second_err'.split());[w.writerow([o[0],int(o[1]),'%.6f'%o[2],'%.6f'%o[3]]+['%.6f'%v for v in o[7:11]]) for o in out];np.savetxt(f'shape_{a[0]}_{a[1]}_{a[2]}.csv',np.c_[X,M],fmt='%.5f',delimiter=',')
