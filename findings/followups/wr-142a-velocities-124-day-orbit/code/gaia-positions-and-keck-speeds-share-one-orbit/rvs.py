"""WR 142a: speeds from 45 faint Gaia spectra (846-870 nm, broad C III and other wind lines). Template = smoothed mean; each spectrum = (a + b x)(template shifted)."""
import csv,glob,sys,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
C=299792.458;w=np.arange(8462.,8698.,.25)
T={r['transit_id']:float(r['obs_time_rv'])+55197 for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE_2068434332539101056.csv'))}
def load():
    t,F,E=[],[],[]
    for f in sorted(glob.glob('d/sp/*.csv')):
        R=list(csv.DictReader(open(f)));a=np.array([(float(r['wavelength'])*10,float(r['flux'] or 'nan'),float(r['flux_error'] or 'nan')) for r in R]);g=np.isfinite(a).all(1)&(a[:,2]>0);m=np.median(a[g,1]);t.append(T[R[0]['transit_id']]+.0)
        x=np.interp(w,a[g,0],a[g,1]/m);e=np.interp(w,a[g,0],a[g,2]/m);F.append(x);E.append(e)
    t,F,E=np.array(t),np.array(F),np.array(E);s=gf(np.median(F,0),8);bad=abs(F-s)>5*E;F=np.where(bad,s,F);E=np.where(bad,9,E);i=np.argsort(t);return t[i],F[i],E[i]
X=(w-8580)/100
def speeds(F,E,sm=8,mask=None,loo=True,deg=1,it=3):
    n=len(F);v=np.zeros(n);k=np.ones(len(w),bool) if mask is None else mask
    for _ in range(it):
        G=np.array([np.interp(w*(1+v[j]/C),w,F[j]/np.polyval(np.polyfit(X,F[j]/gf(F.mean(0),sm),deg),X)) for j in range(n)]);I=1/np.median(E,1)**2;S=(G*I[:,None]).sum(0);nv,ne=[],[]
        for j in range(n):
            t=gf((S-G[j]*I[j])/(I.sum()-I[j]) if loo else S/I.sum(),sm);d=np.gradient(t,w)*w/C;A=np.c_[[t*X**q for q in range(deg+1)]+[-d]].T;W=k/E[j];q=np.linalg.lstsq(A*W[:,None],F[j]*W,rcond=None)[0];V=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]))
            nv.append(q[-1]/q[0]);ne.append(V[-1,-1]**.5/q[0])
        v=np.array(nv);v-=np.average(v,weights=1/np.array(ne)**2)*0+v.mean()
    return v,np.array(ne)
def orbit(t,v,e,P,T0=57912.):
    f=2*np.pi*(t-T0)/P;A=np.c_[np.cos(f),np.sin(f),np.ones(len(t))];n=0.
    for _ in range(20):
        W=1/np.hypot(e,n);q=np.linalg.lstsq(A*W[:,None],v*W,rcond=None)[0];r=v-A@q;c=((r*W)**2).sum()/(len(t)-3);n=np.sqrt(max(0,n*n+np.median(e)**2*(c-1)))
    V=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]));W=1/np.hypot(e,n);a=v-np.average(v,weights=W**2);return q,V,((a*W)**2).sum()-((v-A@q)**2*W**2).sum(),n
def KT(q,P,T0=57912.):return np.hypot(q[0],q[1]),T0+np.arctan2(q[1],q[0])/2/np.pi*P
if __name__=='__main__':
    t,F,E=load();print('spectra',len(t),'dates MJD',t.min(),t.max())
    parts={'all':None,'846-857':w<8570,'857-870':w>=8570}
    for sm in(4,8,16):
        for nm,m in parts.items():
            for deg in(1,2):
                v,e=speeds(F,E,sm,m,deg=deg);q,V,g,n=orbit(t,v,e,124.42);K,Tm=KT(q,124.42);print('smooth %2d %-8s level order %d: error per spectrum %.0f, extra %.0f; K %.1f +- %.1f km/s, largest speed at MJD %.1f (phase of 57912: %.2f), gain %.1f'%(sm,nm,deg,np.median(e),n,K,np.trace(V[:2,:2]/2)**.5,Tm,((Tm-57912)/124.42)%1,g))
    v,e=speeds(F,E);np.savetxt('speeds.csv',np.c_[t,v,e],fmt='%.3f',delimiter=',',header='mjd,km_s,error',comments='')
