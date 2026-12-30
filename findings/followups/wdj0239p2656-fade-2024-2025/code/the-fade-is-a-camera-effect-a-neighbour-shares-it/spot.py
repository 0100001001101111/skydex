"""ZTF's own star lists: change of catalogue brightness and fit quality of every star of the chip quarter, against its distance from our star and its place on the chip"""
import glob,numpy as np,pandas as pd
from astropy.io import fits
from scipy.spatial import cKDTree
S=(39.813293,26.935546); C=np.cos(np.radians(S[1])); L=[]
for f in sorted(glob.glob('cat/*.fits')):
    try: h=fits.open(f); d=h[1].data
    except Exception: continue
    b=f.split('_')[3]; y=f.split('_')[1]; mj=pd.Timestamp(y[:8]).to_julian_date()-2400000.5+float('.'+y[8:]); k=(d['flags']==0)&(d['snr']>15); L.append((mj,b,np.c_[(d['ra'][k]-S[0])*C*3600,(d['dec'][k]-S[1])*3600,d['mag'][k],d['chi'][k],d['sharp'][k],d['xpos'][k],d['ypos'][k]]))
print('lists',len(L))
for b in('zg','zr'):
    K=[l for l in L if l[1]==b]; ref=max((l for l in K if not 60614<l[0]<60750),key=lambda l:len(l[2])); R=ref[2]; T=cKDTree(R[:,:2]); M=np.full((len(K),len(R),5),np.nan)
    for i,(t,_,a) in enumerate(K): q,j=T.query(a[:,:2],distance_upper_bound=1.5); g=np.isfinite(q); M[i,j[g]]=a[g][:,2:7]
    t=np.array([l[0] for l in K]); Z=np.nanmedian(M[:,:,0]-np.nanmedian(M[:,:,0],0),1); M[:,:,0]-=Z[:,None]
    base=((t>60480)&(t<60614))|(t>60870); r=np.hypot(R[:,0],R[:,1])
    for n,fa in(('Nov-Dec',(t>60614)&(t<60676)),('Jan-Mar',(t>60676)&(t<60750))):
        ok=(np.isfinite(M[base,:,0]).sum(0)>=5)&(np.isfinite(M[fa,:,0]).sum(0)>=4); dm=np.nanmedian(M[fa,:,0],0)-np.nanmedian(M[base,:,0],0); e=np.nanstd(M[base,:,0],0); dc=np.nanmedian(M[fa,:,1],0)/np.nanmedian(M[base,:,1],0); g=np.nanmedian(M[base,:,0],0)+26.2; br=ok&(e<.05)
        me=np.where(r<1.5)[0]; print(f'\n{b} {n}: lists {fa.sum()} against {base.sum()}, stars {br.sum()}'); 
        if len(me): print('   our star: change %+.3f, chi ratio %.2f, chip place %.0f %.0f'%(dm[me[0]],dc[me[0]],np.nanmedian(M[fa,me[0],3]),np.nanmedian(M[fa,me[0],4])))
        for a,c in((2,30),(30,60),(60,120),(120,240),(240,500),(500,4000)):
            k=br&(r>a)&(r<=c)
            if k.sum(): print('   %4d-%4d arcsec: %4d stars, change median %+.3f spread %.3f max %+.3f, chi ratio median %.2f max %.2f'%(a,c,k.sum(),np.median(dm[k]),1.4826*np.median(abs(dm[k]-np.median(dm[k]))),dm[k].max(),np.median(dc[k]),dc[k].max()))
        k=np.where(br&(r<100))[0]; print('   nearest:',' | '.join('%.0f" (%+.0f,%+.0f) m%.1f %+.3f chi x%.2f'%(r[i],R[i,0],R[i,1],g[i],dm[i],dc[i]) for i in k[np.argsort(r[k])][:14]))
        k=br&(dm>.05); print('   stars fainter by more than 0.05: %d of %d; chance %.4f; places on the chip:'%(k.sum(),br.sum(),k.sum()/br.sum()),[(int(np.nanmedian(M[fa,i,3])),int(np.nanmedian(M[fa,i,4])),round(float(dm[i]),3),round(float(dc[i]),1)) for i in np.where(k)[0][:14]])
