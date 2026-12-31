"""Same method on nearby single white dwarfs (Gaia synthetic ugriz): what offsets do the bands have, how good is the one-star fit, and does LDS 191 B stand out?"""
import numpy as np,pandas as pd,pair as Q
from pair import T,ms,RG,glob
from scipy.optimize import least_squares
COL=[37,38,39,24,25,26,27,28]; NM='G BP RP u g r i z'.split(); G=[]
for f in sorted(glob.glob('mod/Table_Mass_*')):
    a=np.array([[float(x) for x in l.split()] for l in open(f).read().split('Pure-helium')[0].split('\n') if len(l.split())==49 and l.split()[0][0].isdigit()]); a=a[np.argsort(a[:,0])]; G.append(np.array([np.interp(T,a[:,0],a[:,c],left=np.nan,right=np.nan) for c in COL]).T)
I=RG((ms,T),np.array(G),bounds_error=False,fill_value=None); d=pd.read_csv('ctl.csv'); d=d[d.u_sdss_mag.notna()&(d.eu<.05)]; tid=5599365360779915008
Y=d[['g3','bp','rp','u_sdss_mag','g_sdss_mag','r_sdss_mag','i_sdss_mag','z_sdss_mag']].values; E=np.hypot(np.c_[np.full((len(d),3),.004),d[['eu','eg','er','ei','ez']].values*1.086],[.01,.01,.01,.03,.01,.01,.01,.015]); plx=d.parallax.values+.03; plx[d.source_id.values==tid]=Q.PLX; dm=5*np.log10(100/plx)
def one(i,off=0):
    b=None
    for m0,t0 in ((.6,12000),(.6,17000),(.5,22000)):
        o=least_squares(lambda p:np.r_[((Y[i]-off-dm[i]-I([[p[0],p[1]*1e4]])[0])/E[i])],[m0,t0/1e4],bounds=([.2,.4],[1.3,3.9])); b=o if b is None or o.cost<b.cost else b
    return np.r_[b.x[0],b.x[1]*1e4,2*b.cost,b.fun]
if __name__=='__main__':
    R=np.array([one(i) for i in range(len(d))]); me=d.source_id.values==tid; k=~me&(R[:,1]>14000)&(R[:,1]<23000)&(R[:,0]>.5)&(R[:,0]<.75)&(R[:,2]<200); print(len(d),'white dwarfs; between 14,000 and 23,000 K and 0.50-0.75 Suns:',k.sum()); 
    off=np.median(R[k,3:]*E[k],0); sc=1.4826*np.median(abs(R[k,3:]*E[k]-off),0); print('typical misfit by band (mag)',dict(zip(NM,off.round(3).tolist())),'scatter',sc.round(3)); print('LDS 191 B misfit minus typical',(R[me][0,3:]*E[me][0]-off).round(3),'raw mass %.3f T %.0f chi2 %.1f'%tuple(R[me][0,:3]))
    R2=np.array([one(i,off) for i in np.where(k|me)[0]]); m2=me[k|me]; print('after removing the typical misfit: neighbours mass %.3f, chi2 middle %.1f, 90%% %.1f; LDS 191 B mass %.3f T %.0f chi2 %.1f; share of neighbours with a worse fit %.2f'%(np.median(R2[~m2,0]),np.median(R2[~m2,2]),np.percentile(R2[~m2,2],90),*R2[m2][0,:3],np.mean(R2[~m2,2]>R2[m2][0,2])))
    a=~me&(R[:,1]>14000)&(R[:,1]<23000)&(R[:,2]<200); print('masses of all %d neighbours in this range: below 0.47 Suns: %d'%(a.sum(),(a&(R[:,0]<.47)).sum())); np.save('off.npy',np.r_[off,sc])
    # pattern test: calibrated leftover colours projected on (two-star mix minus its best single star)
    ix=np.where(k|me)[0]; D={}
    global_Y=Y
    def leftover(mg,dmv):
        o=min((least_squares(lambda p:(mg-dmv-I([[p[0],p[1]*1e4]])[0])/E[me][0],[m0,t0],bounds=([.2,.4],[1.3,3.9])) for m0,t0 in ((.45,1.7),(.6,1.9),(.4,1.3))),key=lambda q:q.cost); return o.fun*E[me][0],o.x
    obs,_=leftover(Y[me][0]-off,dm[me][0]); print('LDS 191 B calibrated leftover (mag)',obs.round(3)); res=R2[~m2,3:]*E[k&~me]; C=np.cov(res.T)+np.diag(np.full(8,2e-6)); Ci=np.linalg.pinv(C,rcond=1e-6)
    pd.DataFrame(dict(source_id=d.source_id.values[k&~me],ra=0)).to_csv('ids.csv',index=False); np.save('res.npy',res); np.save('R2.npy',R2[~m2,:3]); np.save('obs.npy',obs)
    for nm,(M1,t1,M2,t2) in {'0.62 + 0.65 Suns, 19,600 and 9,600 K':(.62,19635,.654,9618),'0.39 + 1.13 Suns, 11,500 and 28,800 K':(.394,11463,1.129,28773)}.items():
        mg=-2.5*np.log10(10**(-.4*I([[M1,t1]])[0])+10**(-.4*I([[M2,t2]])[0])); D,x=leftover(mg,0.); amp=lambda r:(r@Ci@D)/(D@Ci@D); z=np.array([amp(r) for r in res]); np.save('z%d.npy'%int(M1*100),z); print(nm,'looks like one star of %.2f Suns, %.0f K; pattern'%(x[0],x[1]*1e4),D.round(3),'| strength 1 = this pair, 0 = single: LDS 191 B %.2f; singles middle %.2f, scatter %.2f; share of singles at least as high %.3f'%(amp(obs),np.median(z),1.4826*np.median(abs(z-np.median(z))),np.mean(z>=amp(obs))))
