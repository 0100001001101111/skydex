"""DECam: forced brightness of the star and of field stars in every exposure; Gaia positions, shifted by the median offset of the field stars -> dphot.csv"""
import glob,os,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.filterwarnings('ignore'); S=5134239605407145216; N=pd.read_csv('near.csv').fillna({'pmra':0,'pmdec':0}); P=pd.read_csv('ps1.csv').sort_values('nDetections',ascending=False).reset_index(drop=True); c=np.cos(np.radians(-23.44))
RAS,DES=28.234918,-23.437538; N['G']=N.g; ix=[]
for r in N.itertuples():
    k=np.hypot((P.raMean-(r.ra-r.pmra*5.5/3.6e6/c))*c,P.decMean-(r.dec-r.pmdec*5.5/3.6e6))*3600; j=k.idxmin(); ix.append(j if k[j]<.8 else -1)
for b in 'griz': N[b]=[P.loc[j,b+'MeanPSFMag'] if j>=0 and 0<P.loc[j,b+'MeanPSFMag']<25 else np.nan for j in ix]
N['iso']=[((np.hypot((P.raMean-r.ra)*c,P.decMean-r.dec)*3600<5)).sum()<=1 for r in N.itertuples()]; AP=(1.0,1.4,2.0)
def ap(a,x,y,r,b): i,j=np.indices(a.shape); return (np.clip(r+.5-np.hypot(j-x,i-y),0,1)*(a-b)).sum()
def one(f):
    H=fits.getheader(f); a=fits.getdata(f).astype(float); mf=f.replace('_img','_msk'); m=fits.getdata(mf) if os.path.exists(mf) else np.zeros(a.shape); W=WCS(H); t=H['P_MJD-OB']; y=(t-51544.5)/365.25-17.5; L=[];D=[]
    for r in N[N.iso|(N.source_id==S)].itertuples():
        x,z=[float(v) for v in W.all_world2pix(r.ra+r.pmra*y/3.6e6/c,r.dec+r.pmdec*y/3.6e6,0)]; i,j=int(round(z)),int(round(x))
        if not(32<j<a.shape[1]-33 and 32<i<a.shape[0]-33): continue
        s=a[i-32:i+33,j-32:j+33]; d=np.hypot(*(np.indices(s.shape)-32)); k=s[(d>20)&(d<32)&np.isfinite(s)]
        for _ in range(4): k=k[abs(k-np.median(k))<3*1.4826*np.median(abs(k-np.median(k)))]
        b=k.mean(); u,v=x-j+32,z-i+32; mm=m[i-8:i+9,j-8:j+9]; L.append((r,s,b,k.std(),u,v,int((mm>0).sum())))
        if 17<r.G<20:
            ii,jj=np.indices(s.shape); p,q=u,v
            for _ in range(6): w=np.exp(-((jj-p)**2+(ii-q)**2)/2/3.**2)*(s-b); p,q=(w*jj).sum()/w.sum(),(w*ii).sum()/w.sum()
            if np.hypot(p-u,q-v)<6: D.append((p-u,q-v))
    if len(D)<3: return []
    dx,dy=np.median(D,axis=0); sc=1.48*np.median(abs(np.array(D)-[dx,dy]))
    return [dict(f=f.split('/')[-1][2:-9],mjd=t,band=f.split('_')[-3],exp=H['P_EXPTIM'],see=H.get('FWHM',np.nan)*.263,dx=dx,dy=dy,dsc=sc,sid=r.source_id,G=r.G,sky=sd,bad=nb,f0=ap(s,u+dx,v+dy,AP[0]/.263,b),f1=ap(s,u+dx,v+dy,AP[1]/.263,b),f2=ap(s,u+dx,v+dy,AP[2]/.263,b),g=r.g,r=r.r,i=r.i,z=r.z) for r,s,b,sd,u,v,nb in L]
if __name__=='__main__':
    F=sorted(glob.glob('dw/cut/A_*_img.fits'))
    with Pool(8) as p: d=pd.DataFrame([x for r in p.map(one,F) for x in r])
    d.to_csv('dphot.csv',index=False); print(len(F),'exposures,',d.f.nunique(),'measured,',d.sid.nunique(),'stars')
