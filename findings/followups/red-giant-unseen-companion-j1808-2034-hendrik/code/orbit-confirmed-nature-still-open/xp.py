# the double wave in slices of Gaia's low-resolution spectra (BP and RP, single passes)
import csv,sys,numpy as np
from waves import rob
csv.field_size_limit(10**9); S='4094164247651404928'
ar=lambda s:np.array([float(x) if x.strip() not in('','null','NaN') else np.nan for x in s.strip('()').split(',')])
def load(s,edges):
    O={'bp':[],'rp':[]}
    for r in csv.DictReader(open(f'ep/EPOCH_SPECTRUM_XP.{s}')):
        for b in O:
            if not r[b+'_flux']: continue
            u,f,e=(ar(r[b+k]) for k in('_pseudo_wavelength','_flux','_flux_error')); 
            if len(u)!=len(f) or np.isnan(f).sum()>3: continue
            k=np.isfinite(f); u,f,e=u[k],f[k],e[k]; o=np.argsort(u); u,f,e=u[o],f[o],e[o]; c=np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(u))]; v=np.r_[0,np.cumsum(e[1:]**2)]
            q=np.interp(edges[b],u,c); O[b].append((float(r[b+'_obs_time'])-1802.5,*np.diff(q),*np.sqrt(np.diff(np.interp(edges[b],u,v)))))
    return {b:np.array(v) for b,v in O.items()}
def run(s,P,ph=None,edges=None,show=True):
    D=load(s,edges); R=[]
    for b,d in D.items():
        n=len(edges[b])-1; t=d[:,0]
        for i in range(n):
            f,e=d[:,1+i],d[:,1+n+i]; m=f/np.median(f); k=np.isfinite(m)&(abs(m-1)<.9); w=4*np.pi*t[k]/P-ph; v=2*np.pi*t[k]/P; p,sc,C,_=rob(np.c_[np.cos(w),np.sin(w),np.cos(v),np.sin(v),np.ones(k.sum())],m[k]); a=-p[0]/p[4]*1.086; R.append((b,edges[b][i],edges[b][i+1],np.median(f),a,C[0,0]**.5*1.086/p[4],sc))
            if show: print('  %s %4.0f-%-4.0f flux %8.1f wave %.4f +- %.4f scatter %.3f (photon %.3f)'%(*R[-1],np.median(e/np.median(f))))
    return R
if __name__=='__main__':
    from waves import gaia,fit
    L=gaia('ep/EPOCH_PHOTOMETRY.'+S); P=52.068; t,m,f=L['g']; p=rob(np.c_[np.cos(4*np.pi*t/P),np.sin(4*np.pi*t/P),np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P),np.ones(len(t))],m)[0]; ph=np.arctan2(p[1],p[0])
    r=next(csv.DictReader(open('ep/MEAN_SPECTRUM_XP.'+S)))
    E={b:np.arange(0,61,5.) for b in('bp','rp')}; run(S,P,ph,E)
