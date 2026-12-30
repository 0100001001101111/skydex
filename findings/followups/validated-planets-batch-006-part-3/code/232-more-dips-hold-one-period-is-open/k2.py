# K2 and Kepler light curves of the planets: strength, odd against even, second dip, duration; EVEREST and K2SFF
import csv,re,glob,sys,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from scipy.ndimage import median_filter; from load import cat
A=cat()
def raw(f):
    h=fits.open(f); n=f.split('/')[-1]
    if 'everest' in n: d=h[1].data; return d['TIME']+2454833.,d['FLUX'],(d['QUALITY']&((1<<22)|(1<<23)|(1<<24)))==0
    if 'k2sff' in n: d=h['BESTAPER'].data; return d['T']+2454833.,d['FCOR'],d['MOVING']==0
    d=h[1].data; return d['TIME']+2454833.,d['PDCSAP_FLUX'],d['SAP_QUALITY']==0
def lc(c,src,dur,mask=True):
    m=re.search(r'EPIC (\d+)',c['object_name']); i=m[1] if m else '%09d'%int(re.search(r'KIC (\d+)',c['identifiers'])[1]); F=sorted(f for f in glob.glob('k2/*%s*'%i) if (src in f if src!='mission' else ('hlsp' not in f)))
    T,Y,E=[],[],[]
    for f in F:
        t,y,g=raw(f); t,y=np.array(t,float),np.array(y,float); k=g&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[k],y[k]
        if len(t)<200: continue
        seg=np.r_[0,np.cumsum(np.diff(t)>.4)]
        for s in range(seg.max()+1):
            q=seg==s
            if q.sum()<60: continue
            a,z=t[q],y[q]; w=int(max(1.,4*dur)*48.9)|1; r=z/median_filter(z,w,mode='nearest')-1; r=r-np.median(r)
            e=1.4826*np.median(abs(r)); ok=r<4*e; ok[:4]=False; ok[-4:]=False; T+=list(a[ok]); Y+=list(r[ok]*1e6); E+=list(np.full(ok.sum(),e*1e6))
    t,y,e=map(np.array,(T,Y,E)); 
    if mask and len(t):
        for b in A:
            if b['tic']==c['tic'] and b['object_name']!=c['object_name']: p,q,h=float(b['period_days']),float(b['transit_bjd_tdb']),float(b['duration_hours']); k=abs((t-q+p/2)%p-p/2)>h/48+.03; t,y,e=t[k],y[k],e[k]
    return t,y,e
def dep(t,y,e,P,t0,dur): x=(t-t0+P/2)%P-P/2; m=abs(x)<dur*.45; w=1/e**2; return (-(y*w)[m].sum()/w[m].sum(),w[m].sum()**-.5,m) if m.any() else (np.nan,np.nan,m)
def job(c,src):
    P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; t,y,e=lc(c,src,dur)
    if len(t)<300: return None
    Q=np.arange(0,P,dur/3); z=np.array([(lambda r:r[0]/r[1])(dep(t,y,e,P,t0+q,dur)) for q in Q]); off=(Q>1.5*dur)&(Q<P-1.5*dur); sc=max(1.,1.4826*np.nanmedian(abs(z[off]-np.nanmedian(z[off])))); d,s,m=dep(t,y,e,P,t0,dur); n=np.round((t-t0)/P)
    N=sorted(set(n[m])); one=[(k,)+dep(t[n==k],y[n==k],e[n==k],P,t0,dur)[:2] for k in N]; o=[dep(t[n%2==j],y[n%2==j],e[n%2==j],P,t0,dur)[:2] for j in(0,1)]; h=dep(t,y,e,P,t0+P/2,dur)
    # duration: box, free length
    best=[]
    for D in np.arange(.3,2.01,.05)*dur:
        for a in np.arange(-.3,.31,.1)*dur: dd,ss,mm=dep(t,y,e,P,t0+a,D/.9); best.append(((dd/ss)**2 if dd>0 else 0,D*24))
    b=np.array(best); q=b[b[:,0]>b[:,0].max()-4*sc**2][:,1]; k2=max(range(len(one)),key=lambda j:one[j][1]/one[j][2]); r=[x for j,x in enumerate(one) if j!=k2]; wd=sum(x[1]/x[2]**2 for x in r)/max(sum(1/x[2]**2 for x in r),1e-30) if r else np.nan; wz=wd*sum(1/x[2]**2 for x in r)**.5/sc if r else np.nan
    return dict(n=len(one),d=d,s=s*sc,z=d/s/sc,z2=wz,oe=(o[0][0]-o[1][0])/np.hypot(o[0][1],o[1][1])/sc,odd=o[1][0],even=o[0][0],half=h[0]/h[1]/sc,maxoff=np.nanmax(z[off])/sc,D=b[b[:,0].argmax(),1],Dlo=q.min(),Dhi=q.max())
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    L=[c for c in A if c['object_name'][:4] in('EPIC','KOI-')]; J=[(c,s) for c in L for s in(('everest','k2sff') if c['object_name'][0]=='E' else('mission',))]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(job,*zip(*J)))
    for (c,s),r in zip(J,R):
        print('%-17s %-7s P %.3f entry %.0f ppm %.1f h |'%(c['object_name'],s,float(c['period_days']),float(c['depth_ppm']),float(c['duration_hours'])),'none' if r is None else 'n %d depth %.0f+-%.0f z %.1f w/o best %.1f | odd-even %.1f (%.0f/%.0f) half %.1f other max %.1f | box %.1f h (%.1f-%.1f)'%tuple(r[k] for k in('n','d','s','z','z2','oe','odd','even','half','maxoff','D','Dlo','Dhi')))
