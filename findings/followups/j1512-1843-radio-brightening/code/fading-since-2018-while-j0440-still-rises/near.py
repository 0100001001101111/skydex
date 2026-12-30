# J1512 and J0440: every neighbour with its distance, brightness in each pass scaled as in control.py
import csv,numpy as np
from cadc import P
O=list(csv.DictReader(open('flux.csv'))); N=list(csv.DictReader(open('neighbours.csv')))
for k in ('J1512','J0440'):
    o=[x for x in O if x['name']==k]; sc=np.array([float(x['scale']) for x in o]); s=np.array([float(x['point']) for x in o]); n=[x for x in N if x['name']==k]
    b=np.array([[float(x[f'pass{i+1}']) for i in range(len(o))] for x in n])*sc; m=b.mean(1)>2.5; b=b[m]; n=[x for x,q in zip(n,m) if q]; L=np.log(b); L-=L.mean(1)[:,None]; z=np.exp(np.median(L,0)); ra,de=P[k]
    d=np.array([np.hypot((float(x['ra'])-ra)*np.cos(np.radians(de)),float(x['dec'])-de)*60 for x in n]); print(k,'source',' '.join('%.1f'%v for v in s/z))
    for i in np.argsort(d): print('  %5.1f arcmin '%d[i],' '.join('%5.2f'%v for v in b[i]/z),' last/first %.2f'%((b[i]/z)[-1]/(b[i]/z)[0]))
    for q in (20,30): 
        j=d<q
        if j.sum()>1: zz=np.exp(np.median(L[j],0)); print('  only the %d within %d arcmin:'%(j.sum(),q),' '.join('%.1f'%v for v in s/zz))
    # shared drift: slope of log flux with pass, source against neighbours
    t=np.array([float(x['date'][:4])+float(x['date'][5:7])/12 for x in o]); f=lambda y:np.polyfit(t,np.log(y),1)[0]; g=np.array([f(v/z) for v in b]); print('  yearly change source %+.1f%%, neighbours scatter %.1f%%, largest %.1f%%'%(100*f(s/z),100*g.std(),100*abs(g).max()))
