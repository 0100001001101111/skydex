"""Which star loses the light in the second dip; size and time of the dip; blank phases; foreign light; when to look."""
import glob,csv,numpy as np
from astropy.wcs import WCS
from astropy.io import fits
from astropy.time import Time
from tess import cut,light,P,T0
import model as m
from speeds import shape
N={r['source_id'][-6:]:r for r in csv.DictReader(open('near.csv'))} if open('near.csv').readline() else {}
X=np.array([-1e-4,.0723,1.0,np.cos(np.radians(87.70)),-.0162,.5528,1.01,.415])
def z(f,c,w=7):
    t,F=cut(f); h=(t-c)*24; a=F[(h>-15)&(h<-7.5)]; b=F[(h>7.5)&(h<15)]; i=np.abs(h)<w
    return None if min(len(a),len(b),i.sum())<8 else ((a.mean(0)+b.mean(0))/2-F[np.abs(h)<2.5].mean(0),t)
def cen(D):
    D=D-np.median(D); j=np.unravel_index(D[2:9,2:9].argmax(),(7,7)); y0,x0=j[0]+2,j[1]+2; yy,xx=np.mgrid[:11,:11]; W=np.clip(D,0,None)*(((xx-x0)**2+(yy-y0)**2)<6); return np.array([(W*xx).sum(),(W*yy).sum()])/W.sum()
Q=[]
for f in sorted(glob.glob('d/tc_467_*/*.fits')):
    s=int(f.split('_')[2].split('/')[0]); T,L,bg=light(f)
    if np.median(L)<1000: continue
    w=WCS(fits.open(f)[2].header); a=w.all_world2pix([[168.350674,-61.403624]],0)[0]; 
    c={}
    for nm,o in (('main',0),('second',15.82)):
        n=np.round((T.mean()-T0-o)/P); 
        for k in (n-1,n,n+1):
            r=z(f,T0+o+k*P)
            if r is not None and T[0]<T0+o+k*P<T[-1]: c[nm]=cen(r[0])
    if 'main' in c and 'second' in c: d=c['second']-c['main']; Q.append(d); print('S%d second dip minus main eclipse: %.2f %.2f pixel'%(s,*d))
    if 'main' in c: print('S%d main eclipse minus star %.2f %.2f'%(s,*(c['main']-a)))
    if 'second' in c: print('S%d second dip minus star %.2f %.2f'%(s,*(c['second']-a)))
# blank phases, same measure
B=[];R=[]
for f in sorted(glob.glob('d/tc_467_*/*.fits')):
    T,L,bg=light(f)
    if np.median(L)<1000: continue
    for c in np.arange(T[0],T[-1],.25):
        q=(T-c)*24; i=np.abs(q)<1.5; o=(np.abs(q)>8)&(np.abs(q)<20); 
        if i.sum()<5 or (o&(q<0)).sum()<12 or (o&(q>0)).sum()<12: continue
        ph=(c-T0+P/2)%P-P/2; p2=(c-T0-15.82+P/2)%P-P/2; p=np.polyfit(q[o],L[o],1); v=100*(1-(L[i]/np.polyval(p,q[i])).mean())
        if abs(ph)>1.2 and abs(p2)>1.2: B.append(v)
B=np.array(B); print('blank windows %d: scatter %.2f%%, largest dip %.2f%%, above 1%%: %d'%(len(B),B.std(),B.max(),(B>1).sum()))
t=np.linspace(-1,1,4001); 
for nm,o in (('main',0),('second',15.82)):
    F=1-m.flux(t+o,X,third=0); i=F>1e-5; print(nm,'model without foreign light: depth %.2f%%, length %.1f h, middle %.3f d'%(100*F.max(),24*(t[i][-1]-t[i][0]),o+t[F.argmax()]))
fl=lambda g:10**(-.4*(float(g)-10.059908)); print('light of neighbours in RP relative to the star:',[(r['sep'][:4],round(fl(r['phot_rp_mean_mag']),3)) for r in csv.DictReader(open('near.csv'))])
e,w=np.hypot(X[4],X[5]),np.arctan2(X[5],X[4]); tt=np.arange(0,P,.02); S=shape(T0+tt,P,e,w); K=212.9*(4.2/P)**(1/3)/np.sqrt(1-e*e); print('e %.3f, separation of the two line sets for 4.2 Suns: largest %.0f km/s at day %.1f, and %.0f km/s at day %.1f after the eclipse'%(e,K*abs(S.min()),tt[S.argmin()],K*abs(S.max()),tt[S.argmax()]))
n0=int(np.ceil((Time('2027-01-01').jd-2457000-T0)/P)); 
for n in range(n0,n0+3): print('next main',Time(T0+n*P+2457000,format='jd').iso[:16],' second',Time(T0+n*P+15.82+2457000,format='jd').iso[:16])
# plots
k=m.kk==1; q=(m.t[k]-15.82)*24; o=np.argsort(q); x=q[o]; y=100*m.y[k][o]; g=np.arange(-14,14.1,.5); np.savetxt('p_dip.csv',[(a,y[np.abs(x-a)<.25].mean()) for a in g if (np.abs(x-a)<.25).sum()],delimiter=',',header='x,y',comments='',fmt='%.4f')
np.savetxt('p_fit.csv',np.c_[g,100*m.flux(g/24+15.82,X)],delimiter=',',header='x,y',comments='',fmt='%.4f')
k=m.kk==0; print('rms second %.3f%% main %.3f%%'%tuple(100*(m.y-m.flux(m.t,X))[m.kk==j].std() for j in (1,0)))
