"""The same ZTF measurement on eight real planets: is the depth the same as in the catalogue?"""
import os
from ground import *
K=pd.read_csv('d/known.csv'); R=[]
# two clocks of the default table have slipped by the ZTF years. Newer ones, both made without ZTF:
NEW={'Qatar-9 b':(1.54077512,2459275.48370),                                  # Kokori et al. 2023
     'Wendelstein-2 b':((2459420.283409-2455679.2544)/2135,2459420.283409)}  # from the first time (Obermeier et al. 2020) to the TESS time on ExoFOP
for f in sorted(glob.glob('zk/*.csv')):
    n,b=f[3:-6].replace('_',' '),f[-5]; k=K[K.pl_name==n].iloc[0]; d=pd.read_csv(f); 
    if len(d)<30: continue
    d=d[(d.catflags==0)&(d.magerr<.06)]; t=d.hjd.values+69.2/86400; m=d.mag.values*1e3; e=np.hypot(d.magerr.values*1e3,5); P,T0=NEW.get(n,(k.pl_orbper,k.pl_tranmid)); fo=lambda s:((t-T0-s*P+P/2)%P-P/2)*24; h=fo(0); T=k.pl_trandur; M,_=clean(t,m,e,d.oid.values,abs(h)>T/2+.2,0); s=1.48*np.nanmedian(abs(M)); e=np.maximum(e,s); M=np.clip(M,-4*s,150); rs=max(.3,1-2.2*k.pl_ratror)
    def q(h): w=trap(h,1,T,T*rs); j=(w>0)&np.isfinite(M); B=(w[j]**2/e[j]**2).sum(); return ((w[j]*M[j]/e[j]**2).sum()/B if B else np.nan,B**-.5 if B else np.nan,j.sum())
    x=q(h); D=1085.7*k.pl_trandep/100; D=1085.7*1.12*k.pl_ratror**2 if n=='Wendelstein-2 b' else D;   # its table depth (7.8%) does not fit its radius ratio (0.176)
    z=np.nanstd([q(fo(u))[0] for u in np.linspace(.08,.92,150)]); R.append((n,b,D,x[0],z,x[2],x[0]/D,z/D)); print('%-16s %s catalogue %5.1f mmag, ZTF %5.1f +- %4.1f (%d points) ratio %.2f +- %.2f'%R[-1])
R=pd.DataFrame(R,columns='planet,band,catalogue_mmag,ztf_mmag,err,points,ratio,ratio_err'.split(',')); R.to_csv('known_planets.csv',index=False,float_format='%.2f')
for b in 'gr': x=R[R.band==b]; w=1/x.ratio_err**2; print(b,'mean ratio %.2f +- %.2f'%((x.ratio*w).sum()/w.sum(),w.sum()**-.5))
