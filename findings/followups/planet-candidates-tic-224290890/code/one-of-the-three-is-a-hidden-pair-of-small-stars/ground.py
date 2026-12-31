"""Depth of the dips in ZTF g and r and in Gaia G, BP, RP at the TESS clock. The slow spots of the star are removed with sine waves fitted outside the dips. Controls: the same measurement at 300 other phases, and the half-orbit point."""
import numpy as np,pandas as pd,glob
from shape import trap
C=pd.read_csv('entry/candidates.csv').set_index('tic'); S={224290890:1573497900666734848,377390231:850928202109081728,82202335:646950618854338688}
def load(tic):
    s=S[tic]; o={}
    for b in 'gr':
        d=pd.read_csv(f'zt/{s}_{b}.csv'); d=d[(d.catflags==0)&(d.magerr<.06)]
        if len(d)<15: continue
        t=d.hjd.values+69.2/86400-2457000; m=d.mag.values.astype(float).copy(); g=d.oid.values
        o['ZTF '+b]=(t,m*1e3,np.hypot(d.magerr.values*1e3,5),g)
    d=pd.read_csv(f'd/{s}_EPOCH_PHOTOMETRY.csv')
    for b,n in (('g','Gaia G'),('bp','Gaia BP'),('rp','Gaia RP')):
        q=d[np.isfinite(d[b+'_mag'])&((d.g_n_obs>=5) if b=='g' else True)]; o[n]=(q[b+'_obs_time'].values-1802.5,q[b+'_mag'].values*1e3,np.hypot(1085.7/q[b+'_flux_over_error'].values,1.5),np.zeros(len(q)))
    return o
def fold(t,tic,sh=0):
    P,T=C.period_d[tic],C.t0_bjd_tdb[tic]-2457000; return ((t-T-sh*P+P/2)%P-P/2)*24
def clean(t,m,e,g,out,k=4):
    m=m.copy(); 
    for x in np.unique(g):
        i=g==x
        if (i&out).sum()<8: m[i]=np.nan; continue
        m[i]-=np.median(m[i&out])
    ok=np.isfinite(m); amp=[]
    f=np.arange(1/80,1.2,1/(12*max(t.max()-t.min(),1)/2))
    for _ in range(k):
        i=ok&out; w=1/e[i]**2; y=np.clip(m[i],-5*np.median(abs(m[i]))*1.48,5*np.median(abs(m[i]))*1.48); c=np.cos(2*np.pi*np.outer(f,t[i])); s=np.sin(2*np.pi*np.outer(f,t[i]))
        p=((c*w)@y)**2+((s*w)@y)**2; p=p*2/w.sum(); base=(w*y**2).sum()/len(y)
        if p.max()/base<16: break
        F=f[p.argmax()]; A=np.c_[np.cos(2*np.pi*F*t),np.sin(2*np.pi*F*t),np.ones(len(t))]; q=np.linalg.lstsq(A[i]*w[:,None]**.5,y*w**.5,rcond=None)[0]; m-=A@q; amp.append((round(1/F,3),round(np.hypot(*q[:2]),1)))
    return m,amp
def depth(h,m,e,dur,rs):
    x=trap(h,1,dur,dur*rs); i=x>0; ok=np.isfinite(m); o=ok&~i; sc=1.4826*np.median(abs(m[o]-np.median(m[o]))); s=np.hypot(e,0)*max(1,sc/np.median(e[o])); j=ok&i
    if j.sum()==0: return np.nan,np.nan,0
    w=1/s[j]**2; y=m[j]-np.median(m[o]); return (w*x[j]*y).sum()/(w*x[j]**2).sum(),(w*x[j]**2).sum()**-.5,int(j.sum())
if __name__=='__main__':
    R=[]
    for tic in S:
        dur=C.duration_h[tic]; rp=C.rp_over_rs[tic]; rs={224290890:.79,377390231:.35,82202335:.6}[tic]; exp=1085.7*C[['even_depth_ppm','odd_depth_ppm']].loc[tic].mean()/1e6
        print('\nTIC',tic,'TESS depth %.1f mmag'%exp)
        for n,(t,m,e,g) in load(tic).items():
            h=fold(t,tic); M,amp=clean(t,m,e,g,abs(h)>dur/2+.2); d=depth(h,M,e,dur,rs); z=[depth(fold(t,tic,s),*(lambda q:(q,e))(M),dur,rs)[0] for s in np.linspace(.06,.94,300)]; z=np.array(z); z=z[np.isfinite(z)]; d2=depth(fold(t,tic,.5),M,e,dur,rs)
            o=abs(h)>dur/2+.2
            print('%-8s points %4d scatter %5.1f mmag | in dip %3d depth %6.1f +- %4.1f | other phases: scatter %.1f, as deep %.3f | half orbit %.1f +- %.1f (%d) | spots %s'%(n,len(t),1.4826*np.nanmedian(abs(M[o])),d[2],d[0],d[1],z.std(),(z>=d[0]).mean(),d2[0],d2[1],d2[2],amp)); R.append((tic,n,d[2],d[0],d[1],z.std(),exp,d2[0],d2[1]))
    pd.DataFrame(R,columns='tic,light,points_in_dip,depth_mmag,err,scatter_other_phases,tess_depth,half_orbit,half_err'.split(',')).to_csv('ground.csv',index=False,float_format='%.2f')
