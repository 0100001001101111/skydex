"""Do depth and width of the eclipse drift? Kepler raw 1-minute and 30-minute light, and TESS 2024"""
from kt import *
V=pd.read_csv('variants.csv'); 
def slope(x,y,e):
    ok=e<4*np.median(e); x,y,e=x[ok],y[ok],e[ok]; w=1/e**2; xb=(w*x).sum()/w.sum(); yb=(w*y).sum()/w.sum(); b=(w*(x-xb)*(y-yb)).sum()/(w*(x-xb)**2).sum(); se=(w*(x-xb)**2).sum()**-.5; c=((y-yb-b*(x-xb))**2*w).sum()/(len(x)-2); return b,se*max(1,c**.5),yb,c,len(x)
for c,k in(('s','SAP'),('l','SAP'),('s','PDCSAP'),('l','PDCSAP')):
    q=V[(V.cad==c)&(V.flux==k)&(V.deg==2)&(V.win==.45)]; x=q.epoch.values*P/1000
    for n,e in(('depth','derr'),('width','werr')): b,s,m,ch,N=slope(x,q[n].values,q[e].values); print(f'{c} {k:7s} {n}: {100*b:+.2f} ± {100*s:.2f} % per 1000 d, mean {m:.4f}, chi2/n {ch:.2f}, n {N}')
par=np.loadtxt('shape.txt'); print('shape',par,'full width at half depth (h)',2*par[1]*24)
# crowding by season for SAP
from astropy.io import fits
print('light fraction from target per quarter',[(h[0].header['QUARTER'],round(h[1].header['CROWDSAP'],3)) for h in map(fits.open,sorted(glob.glob('kep/*llc.fits')))])
# TESS: own fit per sector
for sec in(74,80,81):
    h=fits.open(f'lc2/S{sec}.fits'); d=h[1].data; 
    for col in('SAP_FLUX','PDCSAP_FLUX'):
        m=((d['QUALITY']&(0xffff^4096^512^1024))==0)&np.isfinite(d[col])&np.isfinite(d['TIME']); t=d['TIME'][m]+2457000-2454833; f=d[col][m]/np.median(d[col][m]); e=d[col+'_ERR'][m]/np.median(d[col][m])
        ns=[n for n in range(int((t.min()-T0)/P),int((t.max()-T0)/P)+2) if (abs(t-T0-n*P)<.12).sum()>140 and (abs(t-T0-n*P)<WIN).sum()>500]
        def res(z,full=False):
            o=[];cov=0
            for n in ns:
                tc=T0+n*P+z[0]; k=abs(t-T0-n*P)<WIN; x=t[k]-T0-n*P; M=np.vander(x/WIN,3)*(1-model(t[k],tc,par[0]*z[1],par[1]*z[2],par[2],par[3],.0014))[:,None]; w=1/e[k]; c,*_=np.linalg.lstsq(M*w[:,None],f[k]*w,rcond=None); r=(f[k]-M@c)*w; o.append(np.clip(r,-4.5,4.5))
            return np.concatenate(o)
        if not ns: print(sec,col,'none');continue
        r=min((least_squares(res,[s,.6,1.],x_scale=[.01,.1,.1],diff_step=1e-3) for s in(-.02,0,.02)),key=lambda r:r.cost); s=np.sqrt(2*r.cost/len(r.fun)); C=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)))*max(1,s)
        print(f'TESS S{sec} {col:12s} eclipses {ns} O-C {r.x[0]*1440:+.1f} ± {C[0]*1440:.1f} min, depth {r.x[1]:.2f} ± {C[1]:.2f}, width {r.x[2]:.3f} ± {C[2]:.3f}, CROWDSAP {h[1].header["CROWDSAP"]:.2f}')
