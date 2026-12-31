"""The telescope test on comparison stars, and the wobble-free direction against Gaia's own image flag."""
import numpy as np,pandas as pd,os,warnings; warnings.filterwarnings('ignore')
from ap import load,base,fit
from fov import fovs,forms
n=pd.read_csv('d/nb_423270845.csv').set_index('source_id'); c=pd.read_csv('ctl.csv'); me=2665201037380345472
def one(s):
    D=load(s); F=fovs(s,D); X=base(D); p,C,r,n0=fit(X,D[:,3],D[:,4]); q,Cq,_,n1=fit(np.c_[X,(F==1)-1.*(F!=1)],D[:,3],D[:,4]); a,Ca,_,n2=fit(np.c_[X,forms(D,F)],D[:,3],D[:,4]); d=a[5:8]-a[8:11]; w,V=np.linalg.eigh([[d[0],d[1]],[d[1],d[2]]]); i=np.abs(w).argmax(); return len(D),n0,2*q[5],2*Cq[5,5]**.5,n2,np.degrees(np.arctan2(V[0,i],V[1,i]))%180,w[i]
R=[]
for s,k in [(me,'TARGET')]+list(zip(c.source_id,c.kind)):
    if not os.path.exists(f'd/EPOCH_ASTROMETRY_{s}.csv') or os.path.getsize(f'd/EPOCH_ASTROMETRY_{s}.csv')<3000: continue
    try: v=one(s)
    except Exception as e: print(s,k,'failed',type(e).__name__); continue
    x=n.loc[s]; R.append((s,k)+v+(x.ipd_gof_harmonic_phase,x.ipd_frac_high_gof,x.ruwe))
R=pd.DataFrame(R,columns='id kind n left step estep left_forms dir size phase high ruwe'.split()); R.to_csv('ctl_out.csv',index=False); print(R[R.kind!='clean'].round(3).to_string()); q=R[R.kind=='clean']; print('clean stars',len(q),'left over median %.3f max %.3f; |step| median %.3f max %.3f; |step|/error max %.1f'%(q.left.median(),q.left.max(),q.step.abs().median(),q.step.abs().max(),(q.step/q.estep).abs().max()))
