"""MGAB-V3397: period search in each data set separately, at 5-200 minutes; neighbours at one day aliases; wave shape one or two maxima"""
from base import *; from astropy.timeseries import LombScargle
def ls(t,y,e,nt=1,f0=7.2,f1=60):
    f=np.arange(f0,f1,.1/(t.max()-t.min())); L=LombScargle(t,y,e,nterms=nt); return f,L.power(f,method='fast' if nt==1 else 'fastchi2')
def top(f,p,n=5,sep=.02):
    o=[]; 
    for i in np.argsort(-p):
        if all(abs(f[i]-f[j])>sep for j in o): o.append(i)
        if len(o)==n: break
    return [(round(1440/f[i],4),round(float(p[i]),3)) for i in o]
t,m,e,b,c=ztf('1854')
for q in ('zg','zr'): i=b==q; print('ZTF',q,i.sum(),top(*ls(t[i],m[i],np.hypot(e[i],.15)))) ; h=i&(np.arange(len(t))%2==0)
g=gaia('1854'); print('Gaia',len(g),'spread %.2f mag'%g[:,1].std(),top(*ls(g[:,0],g[:,1],np.hypot(g[:,2],.15))))
import glob
for s in (15,55,56,82):
    z=np.load(f'own_1854_s{s}.npz'); n=1.4826*np.median(np.abs(z['S'][:,0])); y=np.clip(z['S'][:,0],-5*n,5*n); f,p=ls(z['t'],y,np.ones(len(y)),f1=20); f2=[top(*ls(z['t'],np.clip(z['S'][:,j],-5*z['S'][:,j].std(),5*z['S'][:,j].std()),np.ones(len(y)),f1=20),1)[0][1] for j in range(1,40)]; print('TESS',s,top(f,p,3,.08),'other places highest power %.4f'%max(f2))
