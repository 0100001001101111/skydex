"""The 8.68 h signal: size in every sector, in the light of A (with B inside) and of C, against 400 other periods; which pixels carry it."""
import zipfile,io,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
def one(s):
    z=zipfile.ZipFile('tc/s%s.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&(np.nanmedian(F,axis=(1,2))>1); t,F=t[k],F[k]; w=WCS(h[2].header); yy,xx=np.mgrid[:13,:13]; med=np.median(F,0)
    P={n:w.all_world2pix([c],0)[0] for n,c in dict(A=(118.796211,-43.875730),C=(118.785854,-43.862479)).items()}; D=[np.hypot(xx-p[0],yy-p[1]) for p in P.values()]; sky=(np.minimum(*D)>3.5)&(med<np.percentile(med,35)); G=F-np.median(F[:,sky],1)[:,None,None]; m=max(1,int(round(.0208/np.median(np.diff(t))))); q=len(t)//m*m; T=t[:q].reshape(-1,m).mean(1); out={}
    def clean(L):
        L=L/np.median(L); y=np.median(L[:q].reshape(-1,m),1)-1; y=y-np.array([np.median(y[abs(T-x)<.75]) for x in T]); g=abs(y)<5*1.48*np.median(abs(y)); return T[g],y[g]
    def amp(T_,y,f):
        A=np.c_[np.ones(len(T_)),np.cos(2*np.pi*f*T_),np.sin(2*np.pi*f*T_)]; return np.linalg.lstsq(A,y,rcond=None)[0][1:]
    fg=np.r_[np.linspace(1.6,2.55,130),np.linspace(3,5.2,130)]; fg=fg[np.min(abs(fg[:,None]-24/np.array([8.68,4.34])),1)>.15]
    fine=np.arange(2.60,2.93,.002); r={}
    for (n,p),dd in zip(P.items(),D):
        a,y=clean(G[:,dd<1.3].sum(1)); f1=np.array([np.hypot(*amp(a,y,f)) for f in fine]); r[n]=(1e6*np.hypot(*amp(a,y,24/8.68)),1e6*np.hypot(*amp(a,y,48/8.68)),1e6*np.percentile([np.hypot(*amp(a,y,f)) for f in fg],99),24/fine[f1.argmax()],1e6*f1.max(),a,y)
    return s,r
if __name__=='__main__':
    with Pool(8) as p: R=p.map(one,(7,8,34,35,61,62,88,89))
    for n in 'AC':
        print(n,'sector: size at 8.68 h, at 4.34 h, 99% level of other periods, best period 8.2-9.2 h, its size (ppm)')
        for s,r in R: print('  S%d %.0f %.0f %.0f %.3f %.0f'%(s,*r[n][:5]))
    # joint period per pair of sectors, and power summed over all sectors
    g=np.arange(1.5,6,.0005)
    for n in 'AC':
        S=np.zeros(len(g))
        for s,r in R:
            a,y=r[n][5:]; y=y/y.std(); 
            for i in range(0,len(g),1000):
                ph=2*np.pi*np.outer(g[i:i+1000],a-a[0]); S[i:i+1000]+=((np.cos(ph)@y)**2+(np.sin(ph)@y)**2)*2/len(y)
        i=S.argmax(); far=abs(g-g[i])>.03; j=np.where(far,S,0).argmax(); print(n,'all sectors: strongest period %.4f h, power %.1f; next %.4f h power %.1f; at half period %.1f'%(24/g[i],S[i],24/g[j],S[j],S[abs(g-2*g[i])<.01].max() if g[i]<3 else -1))
        if n=='A':
            f0=24/8.68; a=np.concatenate([(r['A'][5]*g[i])%1 for s,r in R]); 
            for s,r in R:
                if s in(88,):
                    a,y=r['A'][5:]; ph=((a-a[0])*g[i])%1; b=[(k/20+.025,1e6*np.mean(y[(ph*20).astype(int)==k])) for k in range(20)]; open('p_A.csv','w').write('x,y\n'+''.join('%.3f,%.1f\n'%q for q in b))
                    a,y=r['C'][5:]; ph=((a-a[0])*g[i])%1; b=[(k/20+.025,1e6*np.mean(y[(ph*20).astype(int)==k])) for k in range(20)]; open('p_C.csv','w').write('x,y\n'+''.join('%.3f,%.1f\n'%q for q in b))
