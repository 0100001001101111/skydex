"""TESS light of TIC 270778428: eclipse shapes on even and odd cycles, and a search for a second eclipse at every other phase of 25.42 days."""
import glob,numpy as np,sys
from astropy.io import fits
P,T0=25.42061,1574.1118
def cut(f): h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); ok=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2)); return t[ok],F[ok]
def light(f,plant=0,at=None):
    t,F=cut(f); y,x=np.mgrid[:11,:11]-5; b=np.floor(t*48).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); C=np.array([np.bincount(i,F[:,r,c]) for r in range(11) for c in range(11)]).T/n[:,None]; T=np.bincount(i,t)/n; g=n>=.5*np.median(n); T,C=T[g],C[g]
    m=np.median(C,0); ap=((x*x+y*y)<=1.6**2).ravel(); bg=np.median(C[:,m<np.percentile(m,25)],1); L=C[:,ap].sum(1)-bg*ap.sum(); return T,L,bg
def ph(t,P=P): return (t-T0+P/2)%P-P/2
if __name__=='__main__':
    A=[]; 
    for f in sorted(glob.glob('d/tc_270_*/*.fits')):
        s=int(f.split('_')[2].split('/')[0]); T,L,bg=light(f)
        if np.median(L)<1000: print('S%d left out: star off the detector'%s); continue
        k=np.abs(ph(T))>.25; f0=np.median(L[k]); z=L/f0; 
        # slow changes: running median over 3 days, eclipse and candidate phases kept (window long)
        m=np.array([np.median(z[k&(np.abs(T-a)<1.5)]) if (k&(np.abs(T-a)<1.5)).sum()>20 else np.nan for a in T]); w=z/m; g=np.isfinite(w); A.append((s,T[g],w[g],bg[g])); r=w[g&k]-1; print('S%d light %.0f e/s, scatter %.0f ppm (half hour), lowest outside eclipse %.2f%%'%(s,f0,1.4826e6*np.median(abs(r)),100*r.min()))
        c=np.round((T[g]-T0)/P); i=np.abs(ph(T[g]))<.6
        if (np.abs(ph(T[g]))<.1).sum()>3:
            t1,w1=T[g][i],w[g][i]; X=np.abs(ph(t1)); d=w1[X>.25]; print('    eclipse cycle %d: depth in the middle hour %.2f%%, light lost %.3f %%*d, duration %.2f h at half depth'%(c[i][0],100*(1-np.interp(0,ph(t1),w1)/np.median(d)),100*np.trapezoid(1-w1/np.median(d),t1),24*(X<.2).sum()*0+24*np.sum((1-w1/np.median(d))>.5*(1-w1.min()))/48))
    T=np.concatenate([a[1] for a in A]);W=np.concatenate([a[2] for a in A]); 
    # boxes of the eclipse's own length at all phases, one value per orbit
    best=[]; cov=0; G=np.arange(.3,P-.3,.05)
    for x in G:
        v=[]
        for s,t,w,b in A:
            q=(t-T0-x+P/2)%P-P/2; i=np.abs(q)<4.1/24; o=(np.abs(q)>5.5/24)&(np.abs(q)<14/24)
            if i.sum()>=12 and (o&(q<0)).sum()>=5 and (o&(q>0)).sum()>=5: v.append((s,1e2*(np.median(w[o])-np.median(w[i]))))
        cov+=len(v)>0; best.append((min(q[1] for q in v) if v else np.nan,np.mean([q[1] for q in v]) if v else np.nan,len(v),x))
    B=np.array(best); print('phases covered %.0f%%, twice or more %.0f%%'%(100*np.mean(B[:,2]>0),100*np.mean(B[:,2]>1))); i=np.argsort(-np.nan_to_num(B[:,1],nan=-9))[:8]; print('strongest mean dips (percent, orbits, day after eclipse)',[(round(B[j,1],3),int(B[j,2]),round(B[j,3],2)) for j in i]); print('at the long eclipse',B[np.abs(B[:,3]-11.445)<.03]); np.savetxt('phases.csv',B,delimiter=',',fmt='%.4f')
