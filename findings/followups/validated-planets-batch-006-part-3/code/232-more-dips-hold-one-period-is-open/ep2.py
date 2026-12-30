# EPIC 211645912.01 and comparison K2 planets: local cubic around each transit; the same with a planted dip of the listed depth half a period away
from k2 import *
def local(t,y,P,t0,dur,W=.75):
    O=[]
    for n in np.arange(np.floor((t.min()-t0)/P),np.ceil((t.max()-t0)/P)+1):
        x=t-t0-n*P; m=abs(x)<W; o=m&(abs(x)>.55*dur); i=abs(x)<.4*dur
        if i.sum()<3 or (o&(x<0)).sum()<10 or (o&(x>0)).sum()<10: continue
        k=o.copy()
        for _ in range(3): p=np.polyfit(x[k],y[k],4); r=y-np.polyval(p,x); s=1.4826*np.median(abs(r[k])); k=o&(abs(r)<4*s)
        O.append((int(n),-np.median(r[i])*1e6,1.25*s*1e6/np.sqrt(i.sum())))
    return O
def full(c,src):
    m=re.search(r'EPIC (\d+)',c['object_name'])[1]; T,Y=[],[]
    for f in sorted(g for g in glob.glob('k2/*%s*'%m) if (src in g if src!='mission' else 'hlsp' not in g)): t,y,g=raw(f); t,y=np.array(t,float),np.array(y,float); k=g&np.isfinite(t)&np.isfinite(y)&(y>0); T.append(t[k]); Y.append(y[k]/np.median(y[k]))
    return np.concatenate(T),np.concatenate(Y)
av=lambda O:(sum(a/b**2 for _,a,b in O)/sum(1/b**2 for *_,b in O),sum(1/b**2 for *_,b in O)**-.5,np.median([a for _,a,_ in O]))
if __name__=='__main__':
    for n in('EPIC 211645912.01','EPIC 206226146.01','EPIC 212495601.01','EPIC 211469889.01','EPIC 211535327.01','EPIC 211754962.01'):
        c=[c for c in A if c['object_name']==n][0]; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; D=float(c['depth_ppm'])*1e-6
        for s in('everest','k2sff','mission'):
            t,y=full(c,s); O=local(t,y,P,t0,dur); q=[]
            for f in np.linspace(.15,.85,15): y2=y*(1-D*(abs((t-t0-f*P+P/2)%P-P/2)<dur/2)); q.append((av(local(t,y2,P,t0+f*P,dur))[2],av(local(t,y,P,t0+f*P,dur))[2]))
            q=np.array(q); print('%s %-7s entry %.0f | mean %.0f+-%.0f median %.0f | planted: %.0f+-%.0f, elsewhere %.0f+-%.0f |'%(n,s,D*1e6,*av(O),q[:,0].mean(),q[:,0].std(),q[:,1].mean(),q[:,1].std()),' '.join('%.0f'%o[1] for o in O))
