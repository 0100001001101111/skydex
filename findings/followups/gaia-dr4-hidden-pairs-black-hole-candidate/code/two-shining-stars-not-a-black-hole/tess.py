# TESS images: light of the star in 1 h steps, main and second eclipse each against a straight line through the hours around it
import glob,re,csv,numpy as np
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits
P,T0=8.360098,1718.573
def lc(f):
    h=fits.open(f)[1].data; t=h['TIME']; F=h['FLUX']; ok=np.isfinite(t)&(h['QUALITY']==0)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]; b=np.floor(t*24).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); T=np.bincount(i,t)/n; C=np.zeros((len(u),11,11)); np.add.at(C,i,F); C/=n[:,None,None]
    m=np.median(C,0); faint=m<np.percentile(m,25); bg=np.median(C[:,faint],1); ap=np.zeros((11,11),bool); ap[4:7,4:7]=1; y=C[:,ap].sum(1)-ap.sum()*bg; return T,y/np.median(y),bg
TS=np.array([[float(r['hours'])/24,float(r['tess_pct'])] for r in csv.DictReader(open('src/tess_folded.csv'))]); sh=np.interp(np.arange(0,.35,.01),TS[23:,0],(TS[23:,1]+TS[23::-1,1][:len(TS)-23])/2); bs=np.interp(.33,TS[23:,0],(TS[23:,1]+TS[23::-1,1][:len(TS)-23])/2); sh=np.clip((bs-sh)/(bs-sh[0]),0,1); shape=lambda x:np.interp(abs(x),np.arange(0,.35,.01),sh,right=0)
def one(T,y,c,wid=.8):
    k=abs(T-c)<wid; x=T[k]-c
    if (abs(x)<.12).sum()<3 or (x<-.35).sum()<5 or (x>.35).sum()<5: return None
    A=np.c_[np.ones(k.sum()),x,x*x,-shape(x)]; p=np.linalg.lstsq(A,y[k],rcond=None)[0]; r=y[k]-A@p; return p[3]/p[0],r.std()
if __name__=='__main__':
    L={int(re.findall(r'(\d+)\.fits',f)[0]):f for f in glob.glob('tess/*.fits')}; S=sorted(L)
    with ProcessPoolExecutor(8) as e: R=dict(zip(S,e.map(lc,[L[s] for s in S])))
    X=np.arange(0,1,.02); all_={round(x,2):[] for x in X}
    for s in S:
        T,y,bg=R[s]; print('sector',s,end=': ')
        for x in X:
            for n in range(int((T[0]-T0)//P),int((T[-1]-T0)//P)+2):
                q=one(T,y,T0+(n+x)*P)
                if q: all_[round(x,2)].append((s,*q)); 
                if q and round(x,2) in(0,.52): print('%s %.2f%%'%('MAIN' if x==0 else 'second',100*q[0]),end=' ')
        print()
    med={x:(np.mean([a[1] for a in v]),np.std([a[1] for a in v])/max(1,len(v)-1)**.5,len(v)) for x,v in all_.items() if v}
    print(' '.join('%.2f:%.2f'%(x,100*v[0]) for x,v in med.items())); o=[v[0] for x,v in med.items() if .06<x<.95 and abs(x-.52)>.05]; print('main %.2f +- %.2f%% (%d), second %.2f +- %.2f%% (%d); other phases: scatter %.2f, largest %.2f'%(*[100*z if i<2 else z for i,z in enumerate(med[0])],*[100*z if i<2 else z for i,z in enumerate(med[.52])],100*np.std(o),100*max(o)))
