"""CoRoT and TESS light of both stars: 10-minute (CoRoT) and 30-minute (TESS) means, slow drifts out. Writes d/lc_*.npz"""
import glob,re,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
C={'A':(93.39616,4.38733,1.466718,2460500.499),'B':(92.30624918,6.47238982,7.058593,2460498.889)}
def slow(t,y,w=1.5):     # running median over 1.5 days
    o=np.array([np.median(y[np.abs(t-x)<w/2]) for x in t]); return y/o-1
def corot(f):
    L=open(f).read().split('\n'); h=[l for l in L if l.startswith('|')][0]; c=[x.strip().upper() for x in h.strip('|').split('|')]; D=[l.split() for l in L if l and l[0] not in '\\|']; print(f,c,len(D)); return c,np.array(D,dtype=object)
def binn(t,y,d):
    b=np.floor(t/d).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); T=np.bincount(i,t)/n; Y=np.array([np.median(z) for z in np.split(y[np.argsort(i,kind='stable')],np.cumsum(n)[:-1])]); return T,Y
if __name__=='__main__':
    for s,(ra,de,P,T0) in C.items():
        for z in (6,33,87):
            f=glob.glob('d/tc_%s_%d/*'%(s,z))[0]; h=fits.open(f); d=h[1].data; t=d['TIME']+2457000; F=np.array(d['FLUX'],float); w=WCS(h[2].header); x,y=map(float,w.all_world2pix(ra,de,0)); X,Y=int(round(x)),int(round(y)); ok=(d['QUALITY']==0)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]
            bk=np.median(F,0); pix=bk<np.percentile(bk,25); b=F[:,pix].mean(1); y1=(F-b[:,None,None])[:,Y-1:Y+2,X-1:X+2].sum((1,2)); T,Q=binn(t,y1,1/48); g=np.r_[True,np.diff(T)<1]; 
            Q=slow(T,Q); k=np.abs(Q-np.median(Q))<6*1.4826*np.median(np.abs(Q-np.median(Q))); np.savez('d/lc_%s_T%d.npz'%(s,z),t=T[k],y=Q[k]); print(s,z,'pixel',(x,y),len(T),'scatter %.4f'%(1.4826*np.median(np.abs(Q))))
    for s,f in(('A','d/c_0102382122.tbl'),('B','d/c_0605095089.tbl')):
        t=[];y=[]
        for l in open(f):
            if l[0] in '\\|': continue
            q=l.split()
            if len(q)>5 and q[5]=='0': t.append(float(q[2])); y.append(float(q[3]))
        t=np.array(t)+2451545+.00077; y=np.array(y); T,Q=binn(t,y,1/144); Q=slow(T,Q,3.); k=np.abs(Q-np.median(Q))<8*1.4826*np.median(np.abs(Q-np.median(Q))); np.savez('d/lc_%s_C.npz'%s,t=T[k],y=Q[k]); print(s,'CoRoT',len(T),'scatter %.5f'%(1.4826*np.median(np.abs(Q))),'days %.1f'%np.ptp(T))
