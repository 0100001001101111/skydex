"""Shape of the dip: Kepler light (corrected and raw) around every dip, smooth line per dip, model of a dark disc crossing a limb-darkened star, averaged over the 29.4-minute exposures. Grid over star density, path and size; the faint star gives a share SH of the light, free within its error. -> dip.npz"""
import numpy as np,sys
from multiprocessing import Pool
P,T0=6.67410577,2454969.9407; G=6.674e-11
K=np.array([.07,.08,.09,.10,.11,.12,.14,.17,.21,.27,.35]); Z=np.linspace(0,1.5,151)
def F(z,k,u=(.42,.24),n=161):
    x=np.linspace(-k,k,n); X,Y=np.meshgrid(x,x); on=X**2+Y**2<k*k; r=np.hypot(X[on][None,:]+z[:,None],Y[on][None,:]); mu=np.sqrt(np.clip(1-r*r,0,1)); I=np.where(r<1,1-u[0]*(1-mu)-u[1]*(1-mu)**2,0); return I.sum(1)*(x[1]-x[0])**2/(np.pi*(1-u[0]/3-u[1]/6))
def data(col):
    a=np.genfromtxt('entry/light_around_dips.csv',delimiter=',',skip_header=1); a=a[np.isfinite(a[:,col])]; n,t,y=a[:,0],a[:,1],a[:,col]; H=[];Y=[];S=[]
    for m in np.unique(n):
        i=n==m; h=(t[i]-T0-m*P)*24; v=y[i]; o=(abs(h)>2.4)&(abs(h)<11); k=abs(h)<2.4
        if k.sum()<7 or min((o&(h<0)).sum(),(o&(h>0)).sum())<8: continue
        q=np.polyfit(h[o],v[o],2); r=v-np.polyval(q,h); s=1.48*np.median(abs(r[o])); j=(abs(h)<7)&(abs(r)<5*s); H.append(h[j]);Y.append(r[j]);S.append(np.full(j.sum(),s))
    return map(np.concatenate,(H,Y,S))
B=np.linspace(0,1.25,51); LR=np.linspace(-2.6,1.4,81)      # log10 density in suns
def grid(col):
    h,y,s=data(col); b=np.round(h/.25).astype(int); u=np.unique(b); c=np.array([np.average(h[b==x],weights=1/s[b==x]**2) for x in u]); v=np.array([np.average(y[b==x],weights=1/s[b==x]**2) for x in u]); e=np.array([(1/s[b==x]**2).sum()**-.5 for x in u]); o=abs(c)>2.6; red=max(1,(v[o]/e[o]).std()); e=e*red
    out=np.full((len(LR),len(B),len(K)),1e9); sub=np.linspace(-.245,.245,7)
    FT=[F(Z,k) for k in K]
    for i,l in enumerate(LR):
        ar=(G*1410*10**l*(P*86400)**2/3/np.pi)**(1/3)
        for j,bb in enumerate(B):
            if bb>=ar: continue
            th=2*np.pi*(c[:,None]+sub[None,:]+0)/24/P; z=np.sqrt((ar*np.sin(th))**2+(bb*np.cos(th))**2)
            for m,k in enumerate(K):
                if bb>1+k: continue
                f=np.interp(z,Z,FT[m],right=0).mean(1)*1e6; 
                # share of light: 141 ppm / 0.95% = 0.0148 +- 0.0010; constant free (the smooth line eats a little)
                w=1/e**2; A=np.c_[-f,np.ones(len(f))]; N=(A*w[:,None]).T@A+np.diag([1/.0010**2,1/30**2]); r=(A*w[:,None]).T@v+np.array([.0148/.0010**2,0]); q=np.linalg.solve(N,r); out[i,j,m]=((v-A@q)**2*w).sum()+((q[0]-.0148)/.001)**2+(q[1]/30)**2
    return c,v,e,red,out
if __name__=='__main__':
    with Pool(2) as p: R=p.map(grid,(2,3))
    for n,(c,v,e,red,o) in zip(('corrected','raw'),R):
        i=np.unravel_index(o.argmin(),o.shape); print(n,'light: best density %.2f suns, path %.2f, size ratio %.2f, chi2 %.1f for %d points, extra scatter factor %.2f'%(10**LR[i[0]],B[i[1]],K[i[2]],o.min(),len(c),red))
        for l in range(0,81,8): print('   density %.3f best chi2 +%.1f'%(10**LR[l],o[l].min()-o.min()))
    np.savez('dip.npz',c=R[0][0],v=R[0][1],e=R[0][2],a=R[0][4],b=R[1][4],B=B,LR=LR,K=K)
