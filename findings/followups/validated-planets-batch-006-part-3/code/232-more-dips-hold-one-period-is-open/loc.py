# doubtful TESS cases: local fourth-order curve around each transit instead of the running median; same at other phases, and with a planted dip
import sys
from all import *; import re
C={c['object_name']:c for c in A}
def data(c):
    o={}
    for f in sorted(glob.glob('lc/*%016d_*'%int(c['tic'])))+sorted(glob.glob('sp/*%016d*'%int(c['tic']))):
        d=fits.open(f)[1].data; q=d['QUALITY']; b='qlp' in f; t=d['TIME'].astype(float)+2457000; y=d['SAP_FLUX' if b else 'PDCSAP_FLUX'].astype(float); g=((q&~(1<<12|1<<14))==0 if b else q==0)&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[g],y[g]; y=y/np.median(y)
        k=np.floor(t*96); u,i=np.unique(k,return_inverse=True); n=np.bincount(i); o.setdefault('QLP' if b else 'SPOC',[]).append((np.bincount(i,t)/n,np.bincount(i,y)/n,n>.4*np.median(n)))
    P=float(c['period_days']); r={}
    for s,L in o.items():
        t=np.concatenate([a[g] for a,_,g in L]); y=np.concatenate([b[g] for _,b,g in L]); k=np.argsort(t); t,y=t[k],y[k]
        for b in A:
            if b['tic']==c['tic'] and b['object_name']!=c['object_name']: p,q,h=float(b['period_days']),float(b['transit_bjd_tdb']),float(b['duration_hours']); m=abs((t-q+p/2)%p-p/2)>h/48+.02; t,y=t[m],y[m]
        r[s]=(t,y)
    return r
def local(t,y,P,t0,dur,H,o):
    O=[]
    for n in np.unique(np.round((t-t0)/P)):
        x=t-t0-n*P; m=abs(x)<H; a=m&(abs(x)>.55*dur); i=abs(x)<.42*dur
        if i.sum()<4 or (a&(x<0)).sum()<.5*(H-.55*dur)*96 or (a&(x>0)).sum()<.5*(H-.55*dur)*96: continue
        s=(abs(x)<dur/2)*1.; q=m.copy()
        for _ in range(4):
            X=np.c_[np.vander(x[q]/H,o+1),-s[q]]; G=np.linalg.pinv(X.T@X); p=G@X.T@y[q]; r=y-np.c_[np.vander(x/H,o+1),-s]@p; e=1.4826*np.median(abs(r[q])); q=m&(abs(r)<4*e)
        O.append((int(n),p[-1]*1e6,e*1e6*np.sqrt(G[-1,-1])))
    return O
def av(O):
    n,d,e=np.array(O).T; w=1/(e**2+np.median(e)**2); return (d*w).sum()/w.sum()
if __name__=='__main__':
  for n in sys.argv[1:] or ('TOI-6652.01','TIC 453624696.93','TOI-4637.01','TOI-2446.01','TOI-5495.91'):
    c=C[n]; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; D=float(c['depth_ppm'])*1e-6; R=data(c); print(n,'entry %.0f'%(D*1e6))
    for s,(t,y) in R.items():
        for H,o in((max(.35,2.2*dur),4),(max(.5,3*dur),5)):
            O=local(t,y,P,t0,dur,H,o)
            if not O: continue
            F=np.arange(.05,.96,.02); F=F[(F*P>1.3*dur)&((1-F)*P>1.3*dur)]; z=np.array([av(v) for f in F if (v:=local(t,y,P,t0+f*P,dur,H,o))]); q=np.array([av(v) for f in F[::3] if (v:=local(t,y*(1-D*(abs((t-t0-f*P+P/2)%P-P/2)<dur/2)),P,t0+f*P,dur,H,o))]); od=[x for x in O if x[0]%2]; ev=[x for x in O if x[0]%2==0]; sd=1.4826*np.median(abs(z-np.median(z)))
            print('  %-4s +-%.2f d: depth %.0f (%.1f sigma; other phases %.0f+-%.0f, max %.0f), planted %.0f | odd %.0f (%d) even %.0f (%d) |'%(s,H,av(O),av(O)/sd,np.median(z),sd,z.max(),np.mean(q),av(od) if od else np.nan,len(od),av(ev) if ev else np.nan,len(ev)),' '.join('%d:%.0f+-%.0f'%x for x in O))
