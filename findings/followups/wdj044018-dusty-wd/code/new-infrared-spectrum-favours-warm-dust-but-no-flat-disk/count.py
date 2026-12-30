"""How many background sources per square degree could imitate the excess?"""
import pandas as pd,numpy as np,glob
A=pd.concat([pd.read_csv(f).assign(t=f[3:5]) for f in sorted(glob.glob('aw_*.csv'))]).drop_duplicates(['ra','dec']); Vh=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('vhs_??.csv'))]); Vh=Vh[(Vh.PRIORSEC==0)|(Vh.PRIORSEC==Vh.FRAMESETID)].drop_duplicates('SOURCEID')
from scipy.spatial import cKDTree
xyz=lambda r,d:np.column_stack([np.cos(np.radians(d))*np.cos(np.radians(r)),np.cos(np.radians(d))*np.sin(np.radians(r)),np.sin(np.radians(d))])
T=cKDTree(xyz(Vh.RA2000,Vh.DEC2000)); A=A[(A.cc_flags.astype(str).str.zfill(4).str[:2]=='00')]; d,i=T.query(xyz(A.ra,A.dec)); A['sep']=np.degrees(d)*3600; A['k']=np.where(A.sep<2.5,Vh.KSAPERMAG3.values[i],99.); A['j']=np.where(A.sep<2.5,Vh.JAPERMAG3.values[i],99.); A.loc[(A.j<0)|(A.sep>=2.5),'j']=99
# is there VHS data at the place? at least 5 VHS sources within 2 arcmin
n=T.query_ball_point(xyz(A.ra,A.dec),np.radians(2/60),return_length=True); g=np.random.default_rng(1); c=[(a,b) for a in(68.6,69.6,70.6,71.6) for b in(-9.25,-8.25,-7.25,-6.25)]; R=[]
for a,b in c: r=.45*np.sqrt(g.random(3000)); th=2*np.pi*g.random(3000); R.append(np.column_stack([a+r*np.cos(th)/np.cos(np.radians(b)),b+r*np.sin(th)]))
R=np.concatenate(R); ok=T.query_ball_point(xyz(R[:,0],R[:,1]),np.radians(2/60),return_length=True); area=16*np.pi*.45**2*np.mean(ok>=8); A=A[n>=8]; print('red WISE sources',len(A),'area with VHS %.2f deg2'%area)
W1,W2=16.35,15.07   # excess in magnitudes, see sed.py
import sys
if len(sys.argv)>2: W1,W2=map(float,sys.argv[1:3])
KL=float(sys.argv[3]) if len(sys.argv)>3 else 18.2; col=W1-W2; print('excess W1 %.2f W2 %.2f colour %.2f, K limit %.2f'%(W1,W2,col,KL))
for nm,s in (('W2 excess as bright (+-0.4 mag), any colour above 0.8',abs(A.w2mpro-W2)<.4),('and W1-W2 within 0.3 of the excess',(abs(A.w2mpro-W2)<.4)&(abs(A.w1mpro-A.w2mpro-col)<.3)),('W2 as bright or brighter, W1-W2 within 0.3',(A.w2mpro<W2+.2)&(abs(A.w1mpro-A.w2mpro-col)<.3))):
    k=A[s]; h=k[k.k>KL]; D=len(k)/area; Dh=len(h)/area; print(f'{nm}: {len(k)} = {D:.1f} per deg2; also faint enough in Ks: {len(h)} = {Dh:.2f} per deg2')
    for r in(.16,.26): print('    chance within %.2f arcsec of any of 13,930 white dwarfs: %.4f; faint in Ks %.5f'%(r,13930*np.pi*(r/3600)**2*D,13930*np.pi*(r/3600)**2*max(Dh,1/area)))
