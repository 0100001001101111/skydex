"""Gaia spectra of R 39 by year, and X-shooter of 27 Oct 2020 on the same scale."""
import csv,glob,numpy as np
from astropy.io import fits
info={r['transit_id']:2010+float(r['obs_time_rv'])/365.25 for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE.csv')) if r['obs_time_rv']}
g=np.arange(8470,8695,1.); S=[]
for f in glob.glob('d/sp/*.csv'):
    R=list(csv.DictReader(open(f))); a=np.array([(float(r['wavelength'])*10,float(r['flux']),float(r['flux_error'])) for r in R if r['flux'] and r['flux_error']]); a=a[np.isfinite(a).all(1)&(a[:,2]>0)]
    w=a[:,0]; y=a[:,1]; c=((w>8475)&(w<8488))|((w>8522)&(w<8534))|((w>8568)&(w<8585))|((w>8622)&(w<8645))|((w>8690)&(w<8696)); p=np.polyfit(w[c]-8580,y[c],1); y=y/np.polyval(p,w-8580); S.append((info[R[0]['transit_id']],np.interp(g,w,y),np.std(y[c]-1)))
S.sort(key=lambda s:s[0]); T=np.array([s[0] for s in S]); Y=np.array([s[1] for s in S])
def norm(w,y): c=((w>8475)&(w<8488))|((w>8522)&(w<8534))|((w>8568)&(w<8585))|((w>8622)&(w<8645))|((w>8690)&(w<8696)); return y/np.polyval(np.polyfit(w[c]-8580,y[c],1),w-8580)
d=fits.open('d/x_shootu.fits')[1].data; w=np.ravel(d['WAVE'][0]).astype(float); fl=np.ravel(d['FLUX'][0]).astype(float); w=w*(10 if w.max()<3000 else 1)
if __name__=='__main__':
    print('spectra',len(S),'noise per point %.3f'%np.median([s[2] for s in S]),'xsh wave',w.min(),w.max())
    i=(w>8465)&(w<8700); x=w[i]*1.000275 if 1 else w[i]; X=np.interp(g,x,norm(x,fl[i])); E=[(2014,2016),(2016,2018),(2018,2020)]; M=[Y[(T>=a)&(T<b)].mean(0) for a,b in E]; print('n',[int(((T>=a)&(T<b)).sum()) for a,b in E])
    for k in range(0,len(g),3): print(int(g[k]),*['%.3f'%m[k:k+3].mean() for m in M],'%.3f'%X[k:k+3].mean())
