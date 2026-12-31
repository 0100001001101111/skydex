"""Binary-lens curve by solving the lens equation over the source disc; checked against the stored chi-squared."""
import numpy as np,pandas as pd,sys,time
def amp_ps(z,s,q):
    m1,m2=1/(1+q),q/(1+q);z1,z2=-s*m2,s*m1   # centre of mass at 0
    z=z.ravel();zb=z.conj();n=len(z);P=np.polynomial.polynomial
    # w=(zz-z1)(zz-z2); conj(zz)=zb+m1/(zz-z1)+m2/(zz-z2)=N/w ; zz=z+m1/(conj zz-z1)+m2/(conj zz-z2)
    x=np.zeros((n,3),complex);w=np.array([z1*z2,-(z1+z2),1.]);l=np.array([-(m1*z2+m2*z1),1.,0]) # m1(zz-z2)+m2(zz-z1)
    def N(c):return (zb-c)[:,None]*w+l
    A,B=N(z1),N(z2)
    mul=lambda a,b:sum(np.pad(a[:,[i]]*b,((0,0),(i,a.shape[1]-1-i))) for i in range(a.shape[1]))
    AB=mul(A,B);W=np.tile(w,(n,1)).astype(complex)
    t1=mul(AB,np.c_[-z,np.ones(n)]);t2=mul(W,m1*B+m2*A);p=t1;p[:,:5]-=t2      # degree 5
    c=p/p[:,[-1]];M=np.zeros((n,5,5),complex);M[:,np.arange(1,5),np.arange(4)]=1;M[:,:,4]=-c[:,:5];r=np.linalg.eigvals(M)
    f=lambda u:u-m1/(u.conj()-z1)-m2/(u.conj()-z2);res=abs(f(r)-z[:,None]);J=1-abs(m1/(r-z1)**2+m2/(r-z2)**2)**2
    ok=res<1e-5;return np.where(ok,1/abs(J),0).sum(1)
def curve(x,t,nr=8,sgn=1,u_ld=0.):
    s,q=np.exp(x[0]),np.exp(x[1]);tn=(t-x[6])/np.exp(x[5]);a=x[3];y=(x[2]*np.sin(a)-tn*np.cos(a))+1j*(-x[2]*np.cos(a)-tn*np.sin(a));y=y*sgn
    rho=np.exp(x[4]);R=np.sqrt((np.arange(nr)+.5)/nr);d=[];w=[]
    for i,rr in enumerate(R):
        k=16;ph=2*np.pi*(np.arange(k)+.5*(i%2))/k;d+=list(rho*rr*np.exp(1j*ph));w+=[1-u_ld*(1-np.sqrt(1-rr**2))]*k
    d,w=np.array(d),np.array(w);w/=w.sum();out=np.zeros(len(t))
    for j in range(0,len(t),400):
        Y=y[j:j+400,None]+d[None];out[j:j+400]=amp_ps(Y,s,q).reshape(Y.shape)@w
    return out
def fit(D,m):
    c=0;O={}
    for n,g in D.groupby('series',sort=False):
        f,e=g.flux.values,g.flux_error.values;M=np.c_[m[g.index],np.ones(len(g))];b=np.linalg.lstsq(M/e[:,None],f/e,rcond=None)[0];c+=(((f-M@b)/e)**2).sum();O[n]=b
    return c,O
if __name__=='__main__':
    for ev,ld in(('1122',.45),('2204',0.)):
        D=pd.read_csv(f'publish/new_data/lightcurve_KMT-2024-BLG-{ev}.csv');S=pd.read_csv(f'publish/new_data/solutions_KMT-2024-BLG-{ev}.csv');r=S.iloc[0]
        x=r[['ln_separation','ln_mass_ratio','u0','alpha_rad','ln_rho','ln_tE_days','t0_hjd_minus_2450000']].values.astype(float);t=D.hjd_minus_2450000.values
        for sg in(1,-1):
            T=time.time();m=curve(x,t,4,sg,ld);print(ev,'sign',sg,'chi2 %.1f'%fit(D,m)[0],'stored',r.chi2,'max A',m.max().round(2),'%.0fs'%(time.time()-T),flush=True)
