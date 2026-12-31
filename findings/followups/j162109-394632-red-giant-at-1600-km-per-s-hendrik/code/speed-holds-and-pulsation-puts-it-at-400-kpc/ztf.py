"""ZTF light of J1621+3946: is it a pulsating red giant? Nightly means, period search in three colours with one period."""
import csv,numpy as np
def load(f='d/ztf.csv',ra=245.29,dec=39.77572,r=1.2):
    o={}
    for x in csv.DictReader(open(f)):
        try: m,e,t=float(x['mag']),float(x['magerr']),float(x['hjd'])-2458000
        except ValueError: continue
        if np.hypot((float(x['ra'])-ra)*np.cos(np.radians(dec)),float(x['dec'])-dec)*3600>r or int(x['catflags'])!=0: continue
        o.setdefault((x['filtercode'],x['oid']),[]).append((t,m,e))
    return {k:np.array(v) for k,v in o.items() if len(v)>15}
def nights(o):   # nightly means per oid, oid offsets removed
    out={}
    for (b,i),v in o.items():
        n=np.floor(v[:,0]+.2); q=[]
        for z in np.unique(n): a=v[n==z]; w=1/(a[:,2]**2+.01**2); q.append((np.average(a[:,0],weights=w),np.average(a[:,1],weights=w),1/np.sqrt(w.sum())))
        out[(b,i)]=np.array(q)
    return out
def power(N,P,H=1,trend=True):   # chi2 with constant per oid (and slow trend) vs + sine; amplitudes free per filter
    fs=sorted({k[0] for k in N}); c=0
    for f in fs:
        ks=[k for k in N if k[0]==f]; t=np.concatenate([N[k][:,0] for k in ks]); m=np.concatenate([N[k][:,1] for k in ks]); e=np.hypot(np.concatenate([N[k][:,2] for k in ks]),J.get(f,0)); O=[np.concatenate([np.full(len(N[k]),k==q,float) for k in ks]) for q in ks]; A=O[:]
        if trend: u=(t-1600)/1600; A+= [u,u*u]
        if P:
            for h in range(1,H+1): A+=[np.sin(2*np.pi*h*t/P),np.cos(2*np.pi*h*t/P)]
        A=np.array(A).T/e[:,None]; q=np.linalg.lstsq(A,m/e,rcond=None)[0]; c+=((m/e-A@q)**2).sum()
    return c
J={}
if __name__=='__main__':
    o=load(); N=nights(o); 
    for k,v in N.items(): print(k,'nights %d days %.0f..%.0f median %.3f scatter %.3f error %.3f'%(len(v),v[0,0],v[-1,0],np.median(v[:,1]),v[:,1].std(),np.median(v[:,2])))
    c0=power(N,0); n=sum(len(v) for v in N.values()); print('chi2 constant+slow trend %.0f for %d nights'%(c0,n))
    f=np.arange(1/800,1/2.2,1/3200/6); c=np.array([power(N,1/x) for x in f]); g=c0-c; i=np.argsort(-g); L=[]
    for j in i:
        if all(abs(f[j]-x)>1/1500 for x in L): L.append(f[j]); print('P %.2f d gain %.0f'%(1/f[j],g[j]))
        if len(L)>9: break
    ks=[k for k in N if k[0]=='zr']; 
    for a in range(0,3300,60): 
        v=[x for k in N if k[0]=='zr' for x in N[k][(N[k][:,0]>=a+200)&(N[k][:,0]<a+260),1]]; 
        if len(v)>2: print(a+230,'%.2f(%d)'%(np.median(v),len(v)),end=' ')
    print()
