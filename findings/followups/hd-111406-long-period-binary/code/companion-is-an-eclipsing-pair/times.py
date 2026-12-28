"""Eclipse times of the pair, one per half sector. The shape is the mean folded light curve; each piece is shifted to fit."""
from ecl import *
from scipy.optimize import least_squares,minimize_scalar
def folded(O,P,T0,sh,n=260):
    ph=np.concatenate([((t-T0-s)/P)%1 for (k,t,y),s in zip(O,sh)]);y=np.concatenate([a[2] for a in O]);b=(ph*n).astype(int)%n;m=np.array([np.median(y[b==j]) if (b==j).sum()>3 else np.nan for j in range(n)]);x=(np.arange(n)+.5)/n;g=np.isfinite(m);return x[g],m[g]
def pieces(O):
    o=[]
    for k,t,y in O:
        m=(t[0]+t[-1])/2
        for i in(t<m,t>=m):
            if i.sum()>200:o.append((k,t[i],y[i]))
    return o
def fitt(O,P,T0,it=4):
    A=pieces(O);sh=np.zeros(len(A))
    # first guess for the shifts: coarse scan with a two-dip shape
    for r in range(it):
        x,m=folded(A,P,T0,sh)
        X=np.r_[x-1,x,x+1];M=np.r_[m,m,m];new=[]
        for (k,t,y),s0 in zip(A,sh):
            f=lambda s:(lambda z:np.sum(np.minimum((z-np.median(z))**2,(3000)**2)))(y-np.interp(((t-T0-s)/P)%1,X,M))
            g=np.arange(-.06 if r<2 else -.01,.0601 if r<2 else .0101,.002 if r<2 else .0005)+(0 if r<2 else s0);j=min(g,key=f);new.append(minimize_scalar(f,bounds=(j-.0021,j+.0021),method="bounded",options=dict(xatol=1e-6)).x)
        sh=np.array(new);sh=sh-sh.mean()*0
    x,m=folded(A,P,T0,sh);X=np.r_[x-1,x,x+1];M=np.r_[m,m,m];out=[];rng=np.random.default_rng(1)
    for (k,t,y),s in zip(A,sh):
        mod=lambda q:np.interp(((t-T0-q)/P)%1,X,M);res=y-mod(s);b=[]
        for _ in range(30):   # errors: shifted leftovers
            z=mod(s)+np.roll(res,rng.integers(20,len(res)-20));f=lambda q:np.sum(np.minimum((z-mod(q))**2,3000.**2));g=np.arange(-.006,.0061,.001)+s;j=min(g,key=f);b.append(minimize_scalar(f,bounds=(j-.0011,j+.0011),method="bounded",options=dict(xatol=1e-6)).x)
        E=np.round((t.mean()-T0-s)/P);out.append((k,E,T0+E*P+s,1.48*np.median(abs(np.array(b)-np.median(b)))))
    return out,(x,m)
if __name__=='__main__':
    O=lc();P0=1.30845;best=None
    O2=[a for a in O if a[0] in(37,38)];r=[]
    for p in np.arange(1.3070,1.3110,.00002):v=bls(np.concatenate([a[1] for a in O2]),np.concatenate([a[2] for a in O2]),p,.1)[0];r.append((v,p))
    r.sort(reverse=True);print('sectors 37+38 alone:',[round(float(p),5) for _,p in r[:5]])
    O3=[a for a in O if a[0] in(99,100)];r=[]
    for p in np.arange(1.3070,1.3110,.00002):v=bls(np.concatenate([a[1] for a in O3]),np.concatenate([a[2] for a in O3]),p,.1)[0];r.append((v,p))
    r.sort(reverse=True);print('sectors 99+100 alone:',[round(float(p),5) for _,p in r[:5]])
    t=np.concatenate([a[1] for a in O]);y=np.concatenate([a[2] for a in O]);v,ph=bls(t,y,P0,.08);T0=2300+((ph-(2300/P0)%1)%1)*P0
    R,(x,m)=fitt(O,P0,T0);w=open('times.csv','w');w.write('sector,cycle,time,error\n')
    for k,E,T,e in R:w.write('%d,%d,%.5f,%.5f\n'%(k,E,T,e));print('sector %d cycle %d time %.5f +- %.0f s, shift from a steady clock %.1f min'%(k,E,T,e*86400,(T-T0-E*P0)*1440))
    np.savetxt('fold.csv',np.c_[x,m],delimiter=',',header='phase,ppm',comments='',fmt='%.4f')
