"""TIC 362841715: own eclipse times from TESS image cutouts, one common shape per eclipse kind, three light measurements, errors from shifted noise."""
import glob,numpy as np
from astropy.io import fits
P,TA=21.2343,3118.9503-21.2343;OFF=10.497
def cut(f):
    d=fits.open(f)[1].data;t=np.array(d['TIME'],float);F=np.array(d['FLUX'],float);ok=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2));return t[ok],F[ok]
def light(f,ap):
    t,F=cut(f);y,x=np.mgrid[:F.shape[1],:F.shape[2]];r=np.hypot(x-5,y-5);b=np.floor(t*72).astype(int);u,i=np.unique(b,return_inverse=True);n=np.bincount(i);C=np.array([np.bincount(i,F[:,a,c]) for a in range(F.shape[1]) for c in range(F.shape[2])]).T/n[:,None];T=np.bincount(i,t)/n
    m=np.median(C,0).reshape(F.shape[1:]);A=(r<=ap).ravel();B=(r>2.9).ravel()&(m.ravel()<np.percentile(m[r>2.9],40));return T,C[:,A].sum(1)-np.median(C[:,B],1)*A.sum()
def trap(x,w,p,k):  # V-like dip: exp(-|x/w|^p), softened at the tip
    return np.exp(-(np.sqrt((x/w)**2+k*k)-k)**p)
EV=[]
for f in sorted(glob.glob('d/s*/*.fits')):
    s=int(f.split('/')[1][1:])
    T0,L0=light(f,1.5)
    for kd,o in(('A',0),('B',OFF)):
        for n in range(-60,70):
            c=TA+P+n*P+o
            if T0.min()<c-.15 and c+.15<T0.max() and (abs(T0-c)<.3).sum()>25: EV.append((s,kd,n,c,f))
def seg(e,ap,h=.5):
    T,L=light(e[4],ap);i=abs(T-e[3])<h;return T[i]-e[3],L[i]
def one(x,y,sh,deg=1):
    best=None
    def lin(t0):
        A=np.c_[trap(x-t0,*sh),np.ones(len(x)),x,x*x][:,:2+deg];q=np.linalg.lstsq(A,y,rcond=None)[0];r=y-A@q;return (r*r).sum(),q,r
    G=np.arange(-.08,.0801,.004);v=[lin(a)[0] for a in G];j=int(np.clip(np.argmin(v),1,len(G)-2));fi=np.arange(G[j-1],G[j+1],.00025);w=[lin(a)[0] for a in fi];t0=fi[np.argmin(w)];return t0,*lin(t0)
if __name__=='__main__':
    out=[];R=np.random.default_rng(1)
    from itertools import product
    for kd in'AB':
        E=[e for e in EV if e[1]==kd];S={ap:[seg(e,ap) for e in E] for ap in(1.5,2.3,1.0)}
        best=min((sum(one(x,y,(w,g,k))[1]/np.median(abs(np.diff(y)))**2 for x,y in S[1.5]),(w,g,k)) for w,g,k in product((.11,.125,.14,.155,.17),(1.2,1.5,1.8,2.1),(.05,.2,.4)));sh=best[1];print(kd,'shape',sh)
        for j,e in enumerate(E):
            t=[one(*S[ap][j],sh)[0] for ap in(1.5,2.3,1.0)];t1=one(*S[1.5][j],sh,2)[0];x,y=S[1.5][j];t0,_,q,r=one(x,y,sh);mod=y-r
            b=np.array([one(x,mod+np.roll(r,k)*R.choice([-1,1]),sh)[0] for k in np.linspace(3,len(r)-3,40).astype(int)]);sy=np.std(t+[t1]);out.append((e[0],kd,e[2],e[3]+t0,b.std(),sy,q[0]));print('S%d %s cycle %d  %.4f  noise %.1f min, choice of aperture/baseline %.1f min, light lost %.0f e/s, points %d'%(e[0],kd,e[2],e[3]+t0,b.std()*1440,sy*1440,-q[0],len(x)))
    np.savetxt('times.csv',[(o[0],o[1]=='B',o[2],o[3],np.hypot(o[4],o[5]),-o[6]) for o in out],fmt='%.6f',delimiter=',',header='sector,isB,cycle,btjd,err,loss',comments='')
    D=np.loadtxt('times.csv',delimiter=',',skiprows=1);e=np.hypot(D[:,4],.5/1440);A=np.c_[np.ones(len(D)),D[:,2],D[:,1]]/e[:,None];q=np.linalg.lstsq(A,D[:,3]/e,rcond=None)[0];r=D[:,3]-np.c_[np.ones(len(D)),D[:,2],D[:,1]]@q;print('straight clock: P %.5f B-A %.4f chi2 %.1f of %d; residuals min'%(q[1],q[2],((r/e)**2).sum(),len(D)-3),(r*1440).round(1),'errors',(e*1440).round(1))
