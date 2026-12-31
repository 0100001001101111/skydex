"""The 0.13227 d wave: size per sector, where on the sky, and does it go on while the small star is hidden (second eclipse)?"""
import zipfile,io,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from ecl import geom,flux
p=np.loadtxt('best.csv',delimiter=',',skiprows=1); T,P=p[0],p[1]; F0=1/.13227; Z=[]; W=[]
def basis(t,f): return np.c_[np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)]
for s in(10,37,63,64,90,111):
    z=zipfile.ZipFile('tc/s%d.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2)); t,F=t[k],F[k]; px=WCS(h[2].header).all_world2pix([(153.633153,-55.402237)],0)[0]; yy,xx=np.mgrid[:11,:11]; r=np.hypot(xx-px[0],yy-px[1]); med=np.median(F,0); sky=(r>3)&(med<np.percentile(med,25)); b=np.median(F[:,sky],1); L=F[:,r<1.6].sum(1)-b*(r<1.6).sum(); ex=np.full(len(t),np.median(np.diff(t)))
    ph=(t-T)%P; ph=np.where(ph>P-1,ph-P,ph); pr=abs(ph)*24<9.5; se=abs(ph-5.5999)*24<8.5; out=~pr&~se
    def hp(y,mask,w=.0+.264):   # remove slow changes: running mean over two waves, eclipses handled with the fitted model
        from numpy import interp
        g=np.arange(t[0],t[-1],w/2); m=np.array([np.median(y[mask&(abs(t-a)<w)]) if (mask&(abs(t-a)<w)).sum()>5 else np.nan for a in g]); q=np.isfinite(m); return y-interp(t,g[q],m[q])
    y=hp(L,out); g=out&(abs(y)<5*1.48*np.median(abs(y[out]))); fs=np.arange(7.2,7.95,.002); A=[np.hypot(*np.linalg.lstsq(basis(t[g],f),y[g],rcond=None)[0]) for f in fs]; i=int(np.argmax(A)); c=np.linalg.lstsq(basis(t[g],F0),y[g],rcond=None)[0]; rest=np.arange(3,20,.05); nb=[np.hypot(*np.linalg.lstsq(basis(t[g],f),y[g],rcond=None)[0]) for f in rest if abs(f-F0)>.3]; print('S%d wave %.2f e/s at 0.13227 d; best period %.5f d (%.2f); other periods 99%% %.2f'%(s,np.hypot(*c),1/fs[i],A[i],np.percentile(nb,99)))
    # map of the wave
    M=np.zeros((11,11)); 
    for a in range(11):
        for b_ in range(11): q=F[:,a,b_]-b; q=hp(q,out,.264); M[a,b_]=np.linalg.lstsq(basis(t[g],F0),q[g],rcond=None)[0]@(c/np.hypot(*c))
    n=r<3.2; w=np.clip(M,0,None)*n; print('   centre of the wave: %.1f %.1f px from the star'%((w*xx).sum()/w.sum()-px[0],(w*yy).sum()/w.sum()-px[1]),'star at',px.round(1))
    # inside eclipses: remove a parabola per flat part, compare with the predicted wave
    for nm,ce,hw in(('secondary flat part',5.5999,2.4),('primary flat part',0.,2.4),('control, outside',2.8,2.4),('control, outside 2',9.0,2.4),('control, outside 3',12.0,2.4)):
        for n_ in range(-80,70):
            m=abs(t-(T+n_*P+ce))*24<hw
            if m.sum()<20*(1 if ex[0]<.005 else .3): continue
            B=np.vander(t[m]-t[m].mean(),2); w_=basis(t[m],F0)@c; q=np.linalg.qr(B)[0]; wr=w_-q@(q.T@w_); yr=L[m]-q@(q.T@L[m]); sd=1.48*np.median(abs(np.diff(L[m])))/2**.5; Z.append((nm,(wr@yr)/sd**2,(wr@wr)/sd**2))
for nm in dict.fromkeys(z[0] for z in Z):
    a=sum(z[1] for z in Z if z[0]==nm); b=sum(z[2] for z in Z if z[0]==nm); print('%-22s windows %d: wave there / wave outside = %.2f +- %.2f'%(nm,sum(z[0]==nm for z in Z),a/b,b**-.5))
