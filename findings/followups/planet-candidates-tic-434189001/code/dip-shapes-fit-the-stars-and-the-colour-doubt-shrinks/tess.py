"""Own TESS light curves from the raw images (three circles), clock and shape of the dip, alternate dips, second eclipse -> clock.csv, fold_<star>.csv"""
import numpy as np,pandas as pd,zipfile,io,warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from multiprocessing import Pool
warnings.filterwarnings('ignore'); mad=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
S=dict(P1=(434189001,341.0899199,19.8723230,-5.2,-6.7,13.112,3.44860,2827.8018,1.8),P2=(28438952,350.8610189,24.7879986,8.8,3.9,13.640,1.54653,2826.2419,1.7),P3=(354201899,349.7133845,9.6976304,27.6,-9.2,13.794,1.78953,2826.5859,1.9))
def load(n,s,ap):
    Z=zipfile.ZipFile(f'tc/{n}_{s}.zip'); h=fits.open(io.BytesIO(Z.read([a for a in Z.namelist() if a.endswith('.fits')][0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); q=(d['QUALITY']==0)&np.isfinite(t)&(t>0)&np.isfinite(F).all((1,2)); t,F=t[q],F[q]
    _,ra,de,pa,pd_,tm,*_r=S[n]; yr=(t.mean()-388.5)/365.25; x,y=[float(v) for v in WCS(h[2].header).all_world2pix(ra+pa*yr/3.6e6/np.cos(np.radians(de)),de+pd_*yr/3.6e6,0)]; Y,X=np.mgrid[:15,:15]; R=np.hypot(X-x,Y-y); M=np.median(F,0); dark=(R>3.5)&(M<np.percentile(M[R>3.5],35)); sky=np.median(F[:,dark]-M[dark],1); f=(F-M-sky[:,None,None])[:,R<ap].sum(1); f0=10**(-.4*(tm-20.44)); own=(M-np.median(M[dark]))[R<ap].sum()
    o=np.abs(sky-np.median(sky))<8*mad(sky); return t[o],1+f[o]/f0,own/f0
def trap(x,D,T14,T12,c=200/86400):   # days
    o=0
    for k in(-.33,0,.33): u=np.abs(x+k*c); o=o+np.clip((T14/2-u)/max(T12,1e-4),0,1)
    return D*o/3
def fold(n,ap):
    _,_,_,_,_,_,P,T,H=S[n]; O=[]
    for s in(56,83):
        t,f,_=load(n,s,ap)
        for half in(0,.5):
            for k in range(int((t[0]-T)//P),int((t[-1]-T)//P)+2):
                c=T+(k+half)*P; g=np.abs(t-c)<.2; x=t[g]-c; out=np.abs(x)>H/48+.012
                if (np.abs(x)<H/48).sum()<12 or (x[out]<0).sum()<10 or (x[out]>0).sum()<10: continue
                q=np.polyfit(x[out],f[g][out],2); r=f[g]-np.polyval(q,x)
                for a,b in zip(x,r): O.append((s,half,k,a,b,mad(r[out])))
    return pd.DataFrame(O,columns='sector half k x r e'.split())
def go(a):
    n,ap=a; d=fold(n,ap); P,T,H=S[n][6:]; m=d[(d.half==0)]; 
    f=lambda p:((m.r+trap(m.x-p[0]-p[1]*m.k,abs(p[2]),abs(p[3]),min(abs(p[4]),abs(p[3])/2)))/m.e).values
    b=min((least_squares(f,[0,0,.02,H/24,q],loss='soft_l1',x_scale=[.001,1e-5,.002,.01,.01]) for q in(.005,.012,.03)),key=lambda r:r.cost); C=np.linalg.pinv(b.jac.T@b.jac)**.5 if 0 else np.linalg.pinv(b.jac.T@b.jac); p=b.x; T14,T12=abs(p[3]),min(abs(p[4]),abs(p[3])/2); P2,T2=P+p[1],T+p[0]
    def dep(z,x): s=trap(x,1.,T14,T12); w=1/z.e**2; return -100*(w*s*z.r).sum()/(w*s*s).sum(),100*(w*s*s).sum()**-.5
    x=m.x-p[0]-p[1]*m.k; r=dict(star=n,circle=ap,P=P2,eP=C[1,1]**.5,T=T2,eT=C[0,0]**.5,T14h=T14*24,T12h=T12*24)
    for nm,g in(('all',m.k>-999),('s56',m.sector==56),('s83',m.sector==83),('even',m.k%2==0),('odd',m.k%2==1)): r[nm],r['e_'+nm]=dep(m[g],x[g])
    z=d[d.half==.5]; r['second'],r['e_second']=dep(z,z.x-p[0]-p[1]*z.k)
    r['own_light']=load(n,56,ap)[2]
    if ap==2.: q=pd.DataFrame(dict(h=(x*24),r=m.r*100,e=m.e*100)); q['b']=(q.h/.25).round()*.25; g=q.groupby('b'); pd.DataFrame(dict(h=g.h.median(),v=g.r.mean(),n=g.size())).query('abs(h)<4').round(3).to_csv(f'fold_{n}.csv',index=False)
    return r
if __name__=='__main__':
    with Pool(9) as p: d=pd.DataFrame(p.map(go,[(n,a) for n in S for a in(1.5,2.,2.8)]))
    d.to_csv('clock.csv',index=False); print(d.drop(columns=['P','eP','T','eT']).round(2).to_string()); print(d[['star','circle','P','eP','T','eT']].to_string())
