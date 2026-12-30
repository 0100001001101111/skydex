"""Width, depth and time of the eclipse in TESS images, 2019 to 2024 (all sectors the same way), shape from Kepler"""
from kt import *

from lcbase import load as tl
par=np.loadtxt('shape.txt'); D={}
for s in(14,26,40,41,53,54,74,80,81):
    try: d,i=tl(f'tc/{s}.zip',284.648884,41.014963,ap=1.8)
    except Exception as e: print(s,e); continue
    t=d.t.values+2457000-2454833; f=d.f.values; ex=np.median(np.diff(t)); ok=((d.q.values&(0xffff^4096^512^1024^2048))==0)&np.isfinite(f); t,f=t[ok],f[ok]; ns=[]
    for n in range(int((t.min()-T0)/P),int((t.max()-T0)/P)+2):
        k=abs(t-T0-n*P)<WIN; i_=abs(t-T0-n*P)<.12
        if k.sum()>.7*2*WIN/ex and i_.sum()>.85*.24/ex: ns.append(n)
    nz=[];
    for n in ns:
        k=(abs(t-T0-n*P)<WIN)&(abs(t-T0-n*P)>.12); x=t[k]-T0-n*P; r=f[k]-np.polyval(np.polyfit(x,f[k],2),x); nz.append(1.48*np.median(abs(r)))
    D[s]=(t,f,ex,ns,nz)
def fit(secs,fw=True):
    E=[(s,n) for s in secs for n in D[s][3]]; 
    def res(z):
        o=[]
        for s,n in E:
            t,f,ex,ns,nz=D[s]; j=secs.index(s); k=abs(t-T0-n*P)<WIN; x=t[k]-T0-n*P; M=np.vander(x/WIN,3)*(1-model(t[k],T0+n*P+z[1],par[0]*z[2+j],par[1]*(z[0] if fw else 1),par[2],par[3],ex))[:,None]; c,*_=np.linalg.lstsq(M,f[k],rcond=None); o.append(np.clip((f[k]-M@c)/nz[ns.index(n)],-4.5,4.5))
        return np.concatenate(o)
    b=min((least_squares(res,[1,s0]+[.6]*len(secs),x_scale=[.1,.01]+[.1]*len(secs),diff_step=1e-3) for s0 in(-.015,0,.01)),key=lambda r:r.cost); N=len(b.fun)
    # correlated noise: chi2 of 3-hour-free block means approximated by lag-1 autocorrelation
    r=b.fun; a=np.corrcoef(r[:-1],r[1:])[0,1]; infl=max(1,np.sqrt(2*b.cost/N))*np.sqrt(max(1,(1+a)/(1-a))); C=np.sqrt(np.diag(np.linalg.inv(b.jac.T@b.jac)))*infl; return b.x,C,E,2*b.cost,res
if __name__=='__main__':
    for s in D:
        if not D[s][3]: print(s,'no whole eclipse'); continue
        z,C,E,c,_=fit([s]); print(f'S{s} exposure {D[s][2]*1440:.1f} min eclipses {[n for _,n in E]} width {z[0]:.3f} ± {C[0]:.3f}  O-C {z[1]*1440:+.1f} ± {C[1]*1440:.1f}  depth {z[2]:.2f} ± {C[2]:.2f}')
    for nm,G in(('2019-2020',(14,26)),('2021',(40,41)),('2022',(53,54)),('2019-2022',(14,26,40,41,53,54)),('2024',(74,80,81))):
        G=[s for s in G if s in D and D[s][3]]
        if G: z,C,E,c,res=fit(G); print(f'{nm} {len(E)} eclipses width {z[0]:.3f} ± {C[0]:.3f}, common O-C {z[1]*1440:+.1f} ± {C[1]*1440:.1f}; chi2 at width 1.0/1.1/1.2/1.4 minus best',[round(min((least_squares(lambda q:res([w,*q]),[s0,*z[2:]],x_scale=[.01]+[.1]*len(G),diff_step=1e-3).cost*2 for s0 in(z[1],)),default=0)-c,1) for w in(1.,1.1,1.2,1.4)])
