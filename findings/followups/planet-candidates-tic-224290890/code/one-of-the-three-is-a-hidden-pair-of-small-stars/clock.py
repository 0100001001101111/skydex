"""TIC 377390231: (1) middle time of the dips in each TESS sector from own light; (2) all Gaia points far below the usual level; (3) ZTF and Gaia: the best shift of the dips against the TESS clock in blocks of time"""
import pickle
from ground import *
tic=377390231; P,T0=C.period_d[tic],C.t0_bjd_tdb[tic]-2457000; dur=1.75; rs=.35
def tess_lc(k,R=2.1):
    o=[]
    for r in pickle.load(open('tess.pkl','rb')):
        if r['k']!=k or r['nd']==0: continue
        t,y=r['t'],r['ap'][R].copy(); med=np.median(y); y=y/med; 
        o.append((r['sec'],t,y))
    return o
if __name__=='__main__':
    from scipy.optimize import least_squares
    for R in (1.5,2.1):
      for sec,t,y in tess_lc('B',R):
        h=((t-T0+P/2)%P-P/2)*24; E=np.round((t-T0)/P); H=[];Y=[]
        for e in np.unique(E):
            i=(E==e)&(abs(h)<6); o=i&(abs(h)>1.2)
            if o.sum()<20 or (i&(abs(h)<.8)).sum()<3: continue
            q=np.polyfit(h[o],y[o],2); H.append(h[i]); Y.append(1085.7*(1-y[i]/np.polyval(q,h[i])))
        H=np.concatenate(H); Y=np.concatenate(Y); sc=1.48*np.median(abs(Y[abs(H)>1.2])); keep=abs(Y)<8*sc; H,Y=H[keep],Y[keep]
        L=[]; g=np.arange(-.8,.81,.02)
        for x in g:
            m=trap(H-x,1,dur,dur*rs); a=(m*Y).sum()/(m*m).sum(); L.append((((Y-a*m)**2).sum()/sc**2,a))
        L=np.array(L); k=L[:,0].argmin(); ok=g[L[:,0]<L[k,0]+1]; print('TESS sector',sec,'aperture',R,'shift %.2f h (%.2f to %.2f) depth %.1f +- %.1f mmag'%(g[k],ok.min(),ok.max(),L[k,1],sc/(m*m).sum()**.5))
    D=load(tic); t,m,e,g=D['Gaia G']; m=m-np.median(m); i=m>9; h=fold(t,tic); print('Gaia G far below:',[(int(a),round(b,2),round(c,1)) for a,b,c in sorted(zip(t[i],h[i],m[i]))])
    for lo,hi,n in ((-300,800,'Gaia G'),(800,1800,'Gaia G'),(1100,1800,'ZTF r'),(1800,2600,'ZTF r'),(2600,3400,'ZTF r'),(3400,4500,'ZTF r'),(1100,2600,'ZTF g'),(2600,4500,'ZTF g'),(1100,2600,'ZTF gr'),(2600,4500,'ZTF gr'),(1100,4500,'ZTF gr'),(1100,4500,'ZTF r'),(1100,4500,'ZTF g')):
        q=[]
        for b in (['ZTF g','ZTF r'] if n=='ZTF gr' else [n]):
            t,m,e,g=D[b]; h=fold(t,tic); M,_=clean(t,m,e,g,abs(h)>2.5,0); s=1.48*np.nanmedian(abs(M)); j=(t>lo)&(t<hi)&np.isfinite(M)&(abs(M)<90); q.append((h[j],M[j],np.maximum(e[j],s if 'ZTF' in b else 3.5)))
        h,M,e=map(np.concatenate,zip(*q)); r=[]
        for x in np.arange(-3,3.01,.05):
            w=trap(((h-x+P*12)%(P*24))-P*12,1,dur,dur*rs); b=(w*w/e**2).sum(); a=(w*M/e**2).sum()/max(b,1e-9); r.append((x,a*a*b*np.sign(a),a,b**-.5 if b else 0,(w>.2).sum()))
        r=np.array(r); k=r[:,1].argmax(); z=r[60]; print('%-7s day %d-%d best shift %.2f h chi2 gain %.1f depth %.0f+-%.0f | no shift: gain %.1f depth %.1f+-%.1f from %d'%(n,lo,hi,*r[k,:4],*z[1:]))
