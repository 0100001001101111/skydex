"""HD 111406: vibration of the giant after the eclipses are removed (folded curve of the pair subtracted, eclipse phases cut)"""
import seis;from seis import *
import csv
R=list(csv.DictReader(open('times.csv')));E=np.array([float(r['cycle']) for r in R]);T=np.array([float(r['time']) for r in R])
F=np.genfromtxt('fold.csv',delimiter=',',names=True);Q=[]
for f in sorted(glob.glob('t/*165591132*')):
    h=fits.open(f)[1].data;q=(h['QUALITY']==0)&(h['SAP_FLUX']>0);t,y=np.array(h['TIME'][q],float),np.array(h['SAP_FLUX'][q],float);y/=np.median(y);k=int(re.search(r's(\d{4})',f)[1]);i=[j for j,r in enumerate(R) if int(r['sector'])==k];P=1.30845
    ph=((t-np.interp(t,T[i],T[i]-E[i]*P))/P)%1;y=y/(1+np.interp(ph,F['phase'],F['ppm'],period=1)*1e-6)
    b=np.floor(t*48);u,kk=np.unique(b,return_inverse=True);c=np.bincount(kk);t=np.bincount(kk,t)/c;y=np.bincount(kk,y)/c;s=np.zeros(len(t));br=np.r_[0,np.where(np.diff(t)>.4)[0]+1,len(t)];ok=np.ones(len(t),bool)
    for a,z in zip(br[:-1],br[1:]):
        if z-a<60:ok[a:z]=False;continue
        s[a:z]=y[a:z]/gaussian_filter1d(median_filter(y[a:z],97,mode='nearest'),24,mode='nearest')-1
    t,s=t[ok],s[ok];m=abs(s)<4*1.48*np.median(abs(s));Q.append(psd(t[m],s[m]))
Q=np.array(Q);W=1/np.array([np.median(q[nu>220]) for q in Q]);p=(Q*W[:,None]).sum(0)/W.sum()
for c0 in(None,30.,45.):
    c,w,h,d,_=peak(p,len(Q),lo=15,x0=c0);print('start',c0,'numax %.1f width %.1f height %.2f gain %.0f'%(c,w,h,d))
print('power by range',[(a,round(float(p[(nu>a)&(nu<a+8)].mean()),0)) for a in range(12,130,8)])
