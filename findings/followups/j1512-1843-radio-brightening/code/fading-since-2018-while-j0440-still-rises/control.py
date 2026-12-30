# how often do ordinary neighbours change as much? and does the reference pass or the kind of flux matter?
import csv,numpy as np
from datetime import date
O=list(csv.DictReader(open('flux.csv'))); N=list(csv.DictReader(open('neighbours.csv'))); K=[]; [K.append(o['name']) for o in O if o['name'] not in K]
allr=[]
for k in K:
    o=[x for x in O if x['name']==k]; s=np.array([float(x['point']) for x in o]); pk=np.array([float(x['peak']) for x in o]); tt=np.array([float(x['total']) for x in o]); sc=np.array([float(x['scale']) for x in o]); n=np.array([[float(x[f'pass{i+1}']) for i in range(len(o))] for x in N if x['name']==k])*sc
    b=n[n.mean(1)>2.5]; L=np.log(b); L-=L.mean(1)[:,None]; z=np.exp(np.median(L,0)); w=1.4826*np.median(abs(L-np.median(L,0)),0); y=s/z
    d=[date.fromisoformat(x['date']) for x in o]; open(f'p_{k}.csv','w').write('year,mjy\n'+''.join('%.3f,%.2f\n'%(t.year+t.timetuple().tm_yday/365.25,v) for t,v in zip(d,y)))
    # each neighbour scaled in the same way
    r=(b/z)[:,-1]/(b/z)[:,0]; spread=((b/z).max(1)/(b/z).min(1)); allr+=[(k,a,c,m) for a,c,m in zip(r,spread,b.mean(1))]
    print(k,'n %d'%len(b),'light curve',' '.join('%.1f+-%.1f'%(a,a*q) for a,q in zip(y,w)),'| last/first %.2f max/min %.2f | total-based %s peak-based %s'%(y[-1]/y[0],y.max()/y.min(),' '.join('%.1f'%v for v in tt/z),' '.join('%.1f'%v for v in pk/z)))
    print('    neighbours last/first',' '.join('%.2f'%v for v in sorted(r)),'; max/min',' '.join('%.2f'%v for v in sorted(spread)))
R=np.array([a[1] for a in allr]); S=np.array([a[2] for a in allr]); print('all neighbours',len(R),'last/first >=1.5:',(R>=1.5).sum(),'<=0.6:',(R<=.6).sum(),'max/min>=1.7:',(S>=1.7).sum(), '>=1.3',(S>=1.3).sum(),'median',np.median(S)); print([a for a in allr if a[2]>=1.5])
