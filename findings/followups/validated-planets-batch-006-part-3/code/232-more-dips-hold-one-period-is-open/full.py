# every planet with the local-curve method: TESS stars in QLP, K2 stars in EVEREST and K2SFF
import sys; from loc import *; import k2
def k2data(c,src):
    t,y=[],[]
    m=re.search(r'EPIC (\d+)',c['object_name'])[1]
    for f in sorted(g for g in glob.glob('k2/*%s*'%m) if src in g): a,b,g=k2.raw(f); a,b=np.array(a,float),np.array(b,float); k=g&np.isfinite(a)&np.isfinite(b)&(b>0); t.append(a[k]); y.append(b[k]/np.median(b[k]))
    t,y=np.concatenate(t),np.concatenate(y); k=np.argsort(t); t,y=t[k],y[k]
    for b in A:
        if b['tic']==c['tic'] and b['object_name']!=c['object_name']: p,q,h=float(b['period_days']),float(b['transit_bjd_tdb']),float(b['duration_hours']); u=abs((t-q+p/2)%p-p/2)>h/48+.02; t,y=t[u],y[u]
    return t,y
def loc2(t_,y_,P,t0,dur,H,o,cad):  # local() with the cadence of the data
    O=[]
    for n in np.unique(np.round((t_-t0)/P)):
        k0,k1=np.searchsorted(t_,(t0+n*P-H,t0+n*P+H)); t,y=t_[k0:k1],y_[k0:k1]; x=t-t0-n*P; m=abs(x)<H
        if m.sum()<12: continue
        a=m&(abs(x)>.55*dur); i=abs(x)<.45*dur; need=.4*(H-.55*dur)/cad
        if i.sum()<max(2,.4*.9*dur/cad) or (a&(x<0)).sum()<need or (a&(x>0)).sum()<need: continue
        s=(abs(x)<dur/2)*1.; q=m.copy()
        for _ in range(4):
            if q.sum()<o+3: break
            X=np.c_[np.vander(x[q]/H,o+1),-s[q]]; G=np.linalg.pinv(X.T@X); p=G@X.T@y[q]; r=y-np.c_[np.vander(x/H,o+1),-s]@p; e=1.4826*np.median(abs(r[q])); q=m&(abs(r)<4*e)
        O.append((int(n),p[-1]*1e6,max(e,1e-6)*1e6*np.sqrt(G[-1,-1])))
    return O
def job(a):
    c,s=a; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; D=float(c['depth_ppm']); H=max(.4,2.2*dur)
    if s=='QLP': R=data(c); t,y=R.get('QLP',(np.zeros(0),)*2); cad=1/96
    else: t,y=k2data(c,s); cad=1/48.9
    if len(t)<100: return [c['object_name'],c['batch'],s]+[np.nan]*9
    if s=='QLP' and np.median(np.diff(t))>.015: cad=1/48
    O=loc2(t,y,P,t0,dur,H,4,cad)
    if not O: return [c['object_name'],c['batch'],s]+[np.nan]*9
    F=np.linspace(.04,.96,24); F=F[(F*P>1.2*dur)&((1-F)*P>1.2*dur)]; Z=np.array([av(v) for f in F if (v:=loc2(t,y,P,t0+f*P,dur,H,4,cad))]); sd=max(1.4826*np.median(abs(Z-np.median(Z))),(1/sum(1/(x[2]**2+np.median([q[2] for q in O])**2) for x in O))**.5/2**.5) if len(Z)>4 else np.nan
    f=lambda L:(av(L),(1/sum(1/x[2]**2 for x in L))**.5) if L else (np.nan,np.nan); o,e=f([x for x in O if x[0]%2]),f([x for x in O if x[0]%2==0]); d=av(O); w=max(O,key=lambda x:x[1]/x[2]); r=[x for x in O if x is not w]
    h=loc2(t,y,P,t0+P/2,dur,H,4,cad); ex=max(1,sd/(1/sum(1/x[2]**2 for x in O))**.5)
    return [c['object_name'],c['batch'],s,D,len(O),d,sd,d/sd,av(r)/sd*(len(r)/len(O))**.5 if r else np.nan,(o[0]-e[0])/np.hypot(o[1],e[1])/ex,av(h)/sd if h else np.nan,Z.max()/sd if len(Z) else np.nan]
if __name__=='__main__':
    J=[(c,s) for c in A for s in (('everest','k2sff') if c['object_name'][:4]=='EPIC' else ()) ]+[(c,'QLP') for c in A if c['object_name'][:4] not in('EPIC','KOI-')]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(job,J,chunksize=2))
    w=csv.writer(open('full.csv','w'),lineterminator='\n'); w.writerow('planet,batch,data,entry_depth,transits,depth,error,sigma,sigma_without_best,odd_even_sigma,half_phase_sigma,other_phase_max'.split(',')); w.writerows([[x if isinstance(x,(str,int)) else round(float(x),2) for x in r] for r in R])
    for S in('QLP','everest','k2sff'):
        Q=[r for r in R if r[2]==S]; z=np.array([r[7] for r in Q],float); print(S,len(Q),'no data',np.isnan(z).sum(),[r[0] for r in Q if np.isnan(r[7])],'above 5:',(z>5).sum(),'3.5-5:',((z>3.5)&(z<=5)).sum(),'below 3.5:',(z<=3.5).sum(),'depth ratio %.2f'%np.nanmedian([r[5]/r[3] for r in Q]))
    for r in R:
        if not np.isnan(r[7]) and (r[7]<4 or abs(r[9])>3 or r[10]>3.5): print('%-18s %s %-7s entry %.0f n %d depth %.0f+-%.0f z %.1f w/o best %.1f odd-even %.1f half %.1f other max %.1f'%tuple(r))
