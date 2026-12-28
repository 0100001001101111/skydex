"""HD 111406: the repeating dips in the TESS light curve"""
import glob,re,numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter
def lc(tic='165591132',col='SAP_FLUX'):
    O=[]
    for f in sorted(glob.glob(f't/*{tic}*')):
        h=fits.open(f);d=h[1].data;q=(d['QUALITY']==0)&np.isfinite(d[col])&(d[col]>0);t,y=np.array(d['TIME'][q],float),np.array(d[col][q],float)
        if len(t)<200:continue
        y=y/np.median(y)
        s=np.zeros(len(t));ok=np.ones(len(t),bool);br=np.r_[0,np.where(np.diff(t)>.4)[0]+1,len(t)];dt=np.median(np.diff(t));w=int(1.0/dt)|1
        for a,z in zip(br[:-1],br[1:]):
            if z-a<w*1.5:ok[a:z]=False;continue
            s[a:z]=y[a:z]/median_filter(y[a:z],w,mode='nearest')-1;e=int(.3/dt);ok[a:a+e]=False;ok[z-e:z]=False
        ok&=abs(s)<.3;O.append((int(re.search(r's(\d{4})',f)[1]),t[ok],s[ok]*1e6))
    return O
def bls(t,y,P,dur=.12):
    b=(0,0);n=60;ph=(t/P)%1;i=(ph*n).astype(int)%n;c=np.bincount(i,minlength=n);s=np.bincount(i,y,n);k=max(1,int(round(dur/P*n)));c2=np.r_[c,c];s2=np.r_[s,s];cc,ss=np.r_[0,np.cumsum(c2)],np.r_[0,np.cumsum(s2)];C=cc[k:k+n]-cc[:n];Z=ss[k:k+n]-ss[:n];v=np.where(C>5,-Z/np.sqrt(np.maximum(C,1)),0);j=v.argmax();return v[j],((j+k/2)/n)%1
if __name__=='__main__':
    O=lc()
    for k,t,y in O:
        r=[(bls(t,y,p)[0],p) for p in np.arange(1.0,3.2,.002)];r.sort(reverse=True);print('sector',k,'points',len(t),'noise %.0f ppm'%(1.48*np.median(abs(y))),'best periods',[(round(float(p),3),round(float(v/np.std(y)),1)) for v,p in r[:3]])
    t=np.concatenate([a[1] for a in O]);y=np.concatenate([a[2] for a in O]);o=[]
    for p in np.arange(1.30,1.32,.00001):o.append((bls(t,y,p)[0]/np.std(y),p))
    o.sort(reverse=True);print('all sectors',[(round(p,5),round(float(v),1)) for v,p in o[:6]])
    for p0 in(o[0][1],2*o[0][1]):
        ph=(t/p0)%1;print('folded on %.5f d'%p0);print(' '.join('%.3f:%.0f'%((j+.5)/50,np.median(y[(ph*50).astype(int)==j])) for j in range(50)))
