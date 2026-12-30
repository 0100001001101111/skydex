"""Optional ESO re-extraction. Inputs contain Jones and Boffin A-star velocities,
calculated barycentric shifts and the final HD 146233 rest-frame shift.
Needs numpy, scipy, astropy, pandas, requests. Roughly 105 MB of transfers."""
import numpy as np,pandas as pd,requests,io,time
from pathlib import Path
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from scipy.ndimage import gaussian_filter1d as blur
from scipy.signal import correlate
from scipy.signal.windows import tukey
C=299792.458
folder=Path(__file__).resolve().parent
j=pd.read_csv(folder/'inputs.csv')
def one(data,w,bv):
    a=data['WAVE'].ravel().astype(float)*np.exp(bv/C);f=data['FLUX'].ravel().astype(float)
    s=data['ERR'].ravel().astype(float)
    if np.isnan(s).all():s=.004*f
    good=(f>0)&(s>0)&np.isfinite(s)&(s<np.nanmedian(s)*4.)
    assert a[good].min()<w[0] and a[good].max()>w[-1]
    f=np.interp(w,a[good],f[good]);s=np.interp(w,a[good],s[good])
    fit=gaussian_filter1d(f,115.)
    for _ in range(4):
        ok=(f>fit-np.maximum(fit*.03,2.*s))&(f<fit+np.maximum(fit*.035,3.*s))
        fit=gaussian_filter1d(ok*f,115.)/np.maximum(gaussian_filter1d(ok.astype(float),115.),.001)
    assert np.isfinite(fit).all() and np.all(fit>0)
    y=f/fit;y-=gaussian_filter1d(y,125.)
    return np.clip(y,-1.,1.),float(np.median(fit/s))

def fetch():
 w=5382.*np.exp(1.5*np.arange(12580)/C)
 rows=[]
 for r in j.itertuples():
  res=requests.get('https://dataportal.eso.org/dataportal_new/file/'+r.product,timeout=90)
  res.raise_for_status()
  with fits.open(io.BytesIO(res.content)) as hd:
   y,s=one(hd[1].data,w,r.shift)
  rows.append(np.round(30000*y).astype('i2'))
  time.sleep(2)
 return dict(w=w,y=np.stack(rows),s=np.ones(27),b=j['shift'].values)
def move(y,v):
 x=np.arange(y.shape[1])
 return np.array([np.interp(x-d/1.5,x,a) for a,d in zip(y,v)])
def measure(f):
 w=f['w'];good=f['s'][:-1]>0
 y=f['y'][:-1][good]/30000.;k=f['y'][-1].astype(float)/30000.
 band='mid'
 mask=tukey(len(w),.06)
 for l,r in [(4102,24),(4340,24),(6280,15),(6300,2),(6364,2)]:mask[abs(w-l)<r]=0
 y=np.clip(y-blur(y,11,axis=1),-.22,.22)*mask
 k=(blur(k,1.4)-blur(k,11))*mask
 shifts=[j.v1.values[:26][good],j.v2.values[:26][good],f['b'][:-1][good]]
 R=y.copy(); comps=[np.zeros_like(y) for v in shifts]
 for _ in range(6):
  for i,v in enumerate(shifts):
   R+=comps[i]; aligned=move(R,-v);template=np.median(aligned,axis=0)
   comps[i]=move(np.broadcast_to(template,y.shape),v);R-=comps[i]
 vs=np.arange(-116,117)*1.5
 c=np.array([correlate(a,k,mode='same')[len(k)//2-116:len(k)//2+117] for a in R])
 output=[]
 for idx,cc in zip(np.where(good)[0],c):
  a=np.argmax(cc); v=vs[a]
  if 0<a<len(cc)-1:v+=.75*(cc[a-1]-cc[a+1])/(cc[a-1]-2*cc[a]+cc[a+1])
  output.append([idx,band,v,cc[a]/np.std(cc[abs(vs-v)>25])])
 return np.array([r[2] for r in output])
if __name__=='__main__':
 v=measure(fetch())
 print(v)
 print('Median absolute difference vs stored peaks (km/s)',np.median(abs(v-pd.read_csv(folder/'velocities.csv').velocity.values)))
