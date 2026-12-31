"""Colour of the faint star (Kepler-INT Survey, seeing 0.96 arcsec, so free of its neighbour) turned into Gaia's BP-RP with real field stars; check of the model's colours against the real field. -> star.csv"""
import pandas as pd,numpy as np
from scipy.spatial import cKDTree
L=[l for l in open('d/kis.tsv') if not l.startswith('#') and l.strip()]; import io
k=pd.read_csv(io.StringIO(L[0]+''.join(L[3:])),sep='\t'); 
for c in k: k[c]=pd.to_numeric(k[c],errors='coerce')
g=pd.read_csv('d/field.csv'); xy=lambda r,d:np.c_[(r-295.7036)*np.cos(np.radians(43.9)),d-43.9014]*3600
T=cKDTree(xy(g.ra,g.dec)); d,i=T.query(xy(k.RAJ2000,k.DEJ2000)); j=d<.7; k,g2=k[j].reset_index(drop=True),g.iloc[i[j]].reset_index(drop=True); nn=T.query(xy(g2.ra,g2.dec),k=2)[0][:,1]
me=k.iloc[(np.hypot(*xy(k.RAJ2000,k.DEJ2000).T)).argmin()]; print('star:',me.to_dict())
ok=(nn>5)&g2.phot_g_mean_mag.between(15,18.3)&(abs(g2.phot_bp_rp_excess_factor-1.2)<.15); X=np.c_[k.gmag-k.rmag,k.rmag-k.imag,k.gmag-k.imag]; s=np.array([me.gmag-me.rmag,me.rmag-me.imag,me.gmag-me.imag]); R=[]
for n,e,c in zip(('g-r','r-i','g-i'),X.T,s):
    q=ok&np.isfinite(e)&(abs(e-c)<.06); y=g2.bp_rp[q]; p=np.polyfit(e[q],y,1); r=y-np.polyval(p,e[q]); w=1.48*np.median(abs(r)); print('%s = %.3f -> BP-RP %.3f, scatter of %d field stars %.3f'%(n,c,np.polyval(p,c),q.sum(),w)); R.append((n,np.polyval(p,c),w))
x=np.array([r[1] for r in R]); print('adopted BP-RP %.3f +- 0.05'%x.mean()); pd.DataFrame(R,columns='colour,bp_rp,scatter'.split(',')).to_csv('star.csv',index=False)
# real field against model
m=pd.read_csv('d/gum4.csv',low_memory=False); m['c']=m.mag_bp-m.mag_rp
for lo,hi in ((16.5,17.2),(17.5,18.2)): 
    a=g.bp_rp[g.phot_g_mean_mag.between(lo,hi)].dropna(); b=m.c[m.mag_g.between(lo,hi)].dropna(); print('G %.1f-%.1f BP-RP 5,20,50%% real %s model %s; stars per square degree real %.0f model %.0f'%(lo,hi,np.percentile(a,[5,20,50]).round(2),np.percentile(b,[5,20,50]).round(2),len(a)/(np.pi*.22**2),len(b)/(np.pi*.4**2)))
y=m[m.mag_g.between(18.7,19.4)]; print('model stars',len(y),'dust in the model A0',np.percentile(y.a0,[10,50,90]).round(2)); print(np.c_[y.c,y.v_i,y.teff,y.radius,y.barycentric_distance][:5])
