"""Stars of the four long WFC3 images (F606W, F814W, 2022 and 2025): neighbours out to 16 arcsec that Gaia lacks, chance of an unrelated star close by, and place in the colour-brightness diagram. python3 field.py"""
import csv,glob,sys,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import maximum_filter
RA,DE=290.189179,37.790937; L=open('field.txt','w')
def say(*x): print(*x); print(*x,file=L)
def cat(f):
    h=fits.getheader(f,1); d=np.nan_to_num(fits.getdata(f,1).astype(float)); w=WCS(h); s=.0396; sg=1.4826*np.median(np.abs(d-np.median(d))); y,x=np.nonzero((maximum_filter(d,9)==d)&(d>8*sg)); k=(x>25)&(y>25)&(x<d.shape[1]-26)&(y<d.shape[0]-26); x,y=x[k],y[k]; o=[]
    jj,ii=np.meshgrid(np.arange(-22,23),np.arange(-22,23))
    for X,Y in zip(x,y):
        if (d[Y-22:Y+23,X-22:X+23]==0).mean()>.02: continue
        c=d[Y-22:Y+23,X-22:X+23]; r0=np.hypot(jj,ii); m=np.clip(c-np.median(c[r0>15]),0,None)*(r0<3.5); X1,Y1=X+(m*jj).sum()/m.sum(),Y+(m*ii).sum()/m.sum(); r=np.hypot(jj-(X1-X),ii-(Y1-Y)); bg=np.median(c[(r>14)&(r<21)]); f3=(c-bg)[r<3].sum(); f5=(c-bg)[r<5.05].sum(); pk=c[22,22]-bg
        o.append((X1,Y1,f3,f5,pk/f3,f3/f5 if f5>0 else 9))
    o=np.array(o); o=o[np.isfinite(o).all(1)&(o[:,2]>0)]; ra,de=w.all_pix2world(o[:,0],o[:,1],0); return np.c_[(ra-RA)*3600*np.cos(np.radians(DE)),(de-DE)*3600,o[:,2:]]
C={}
for f in('iexu12030','if7g15030','iexu12040','if7g15040'): C[f]=cat('d/a_%s_drc.fits'%f)
def match(a,b,t=.1): D=np.hypot(a[:,None,0]-b[None,:,0],a[:,None,1]-b[None,:,1]); j=D.argmin(1); return j,D[np.arange(len(a)),j]<t
# put each image on the target
for k,c in C.items(): i=np.argmin(np.hypot(c[:,0],c[:,1])-0*c[:,2]+(c[:,2]<np.percentile(c[:,2],60))*9); z=c[i].copy(); c[:,:2]-=z[:2]; c[:,2:4]/=z[2:4]; say(k,len(c),'points of light')
A=C['iexu12030']; keep=np.ones(len(A),bool); J={}
for k in('if7g15030','iexu12040','if7g15040'): J[k],g=match(A,C[k]); keep&=g
V=np.mean([A[:,2],C['if7g15030'][J['if7g15030'],2]],0)[keep]; I=np.mean([C['iexu12040'][J['iexu12040'],2],C['if7g15040'][J['if7g15040'],2]],0)[keep]; p=A[keep,:2]; v=-2.5*np.log10(V); i=-2.5*np.log10(I); r=np.hypot(*p.T); say('seen in all four images: %d stars'%len(v))
R=[q for q in csv.DictReader(open('d/gaia.csv'))]; gx=np.array([[(float(q['ra'])-RA)*3600*np.cos(np.radians(DE)),(float(q['dec'])-DE)*3600,float(q['phot_g_mean_mag'])] for q in R]); gi=np.hypot(gx[:,None,0]-p[None,:,0],gx[:,None,1]-p[None,:,1]); inG=gi.min(0)<.3
say('stars within 16 arcsec that are at most 6.23 mag fainter in either colour and not in Gaia DR3:')
for k in np.argsort(r):
    if 0<r[k]<16 and min(v[k],i[k])<6.23 and not inG[k]: say('  %.2f arcsec (%.2f E %.2f N): %.2f mag fainter in F606W, %.2f in F814W'%(r[k],*p[k],v[k],i[k]))
b=(r<22)&(r>.3)&(np.minimum(v,i)<6.23); hb=(r<22)&(r>.3)&(np.minimum(v,i)<5.48)
say('density: %.4f stars per square arcsec at most 6.23 mag fainter (%d stars); chance of one within 0.30 arcsec %.2f%%; within 0.20 arcsec at most 5.48 mag fainter %.2f%%; within 1 arcsec %.1f%%'%(b.sum()/np.pi/22**2,b.sum(),100*b.sum()*.3**2/22**2,100*hb.sum()*.2**2/22**2,100*b.sum()/22**2))
# colour-brightness diagram, everything relative to the target
c=v-i; say('\nstars like the target (F606W within 0.5 mag), colour minus the target colour:'); near=(np.abs(v)<.5)&(r>.1); say(' '.join('%.3f/%.2f'%(a,b) for a,b in sorted(zip(c[near],v[near]),key=lambda q:q[1])))
def ridge(x,V,C,wd=.45):
    k=np.abs(V-x)<wd
    for _ in range(6): q=np.polyfit(V[k]-x,C[k],1); z=C-np.polyval(q,V-x); s=1.4826*np.median(np.abs(z[k])); k=(np.abs(V-x)<wd)&(np.abs(z)<max(2.5*s,.02))
    return q,s,k.sum()
o=r>.1; q,s,n=ridge(0,v[o],c[o]); say('main sequence at the target: colour %.3f redder than the target, scatter %.3f (%d stars), slope %.3f mag per mag; target off by %.1f times the scatter'%(q[1],s,n,q[0],-q[1]/s))
q2,s2,n2=ridge(.75,v[o],c[o]); say('an equal pair would hide two stars 0.75 mag fainter: sequence there %.3f redder than the target, scatter %.3f (%d stars): %.1f times the scatter'%(q2[1],s2,n2,q2[1]/s2))
np.savetxt('field_stars.csv',np.c_[p,v,i],delimiter=',',header='east,north,f606w,f814w',comments='',fmt='%.3f')
