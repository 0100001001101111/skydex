"""Mid-eclipse measured in every TESS sector and in Gaia on its own; straight line through them; same for neighbouring cycle counts; prediction for 2027"""
import sys,json,os; from base import *
import warnings; k=sys.argv[1]; f=json.load(open(f'fit_{k}.json')); p,t0,w=f['p'],f['t0'],f['w']; rng=np.random.default_rng(1); L=[]
def ecl(d,ex,ed=2.):
    if ex<1: return np.clip((w/2+ed/2-np.abs(d))/ed,0,1)
    return np.mean([np.clip((w/2+ed/2-np.abs(d+x))/ed,0,1) for x in np.linspace(-ex/2,ex/2,5 if ex<15 else 13)],0)
O=np.arange(-14,14.1,.25)
for s in SEC[k]:
    fn=f'own_{k}_s{s}.npz'
    if not os.path.exists(fn) or (k=='4728' and s==96): continue
    z=np.load(fn); t,y=z['t'],z['S'][:,0]; n=1.4826*np.median(np.abs(y)); y=np.clip(y/n,-6,6); ex=np.median(np.diff(t))*1440; c0=t0+np.round((np.median(t)-t0)/(p/1440))*p/1440
    day=np.floor((t-t[0])/2).astype(int); D=np.unique(day); A=np.zeros((len(D),len(O)));B=A.copy()          # blocks of two days, redrawn for the error
    for j,o in enumerate(O):
        x=ecl(dt(t,p,c0+o/1440),ex); x=x-x.mean(); A[:,j]=[-(x*y)[day==q].sum() for q in D]; B[:,j]=[(x*x)[day==q].sum() for q in D]
    def best(i):
        v=np.maximum(A[i].sum(0),0)**2/B[i].sum(0); j=int(np.clip(v.argmax(),1,len(O)-2)); a=v[j-1:j+2]; return O[j]+.25*.5*(a[0]-a[2])/(a[0]-2*a[1]+a[2]-1e-9)
    b=best(slice(None)); e=np.std([best(rng.integers(0,len(D),len(D))) for _ in range(200)]); L.append((f'S{s}',c0,b,max(e,.05)))
g=gaia(k); sg=np.hypot(g[:,2],.25); 
def gb(i):
    v=[]
    for o in np.arange(-8,8.1,.25): x=ecl(dt(g[i,0],p,t0+o/1440),0); v.append(max((x*(1-g[i,1])/sg[i]**2).sum(),0)**2/max((x*x/sg[i]**2).sum(),1e-9))
    return np.arange(-8,8.1,.25)[int(np.argmax(v))]
b=gb(np.arange(len(g))); e=np.std([gb(rng.integers(0,len(g),len(g))) for _ in range(200)]); q=np.abs(dt(g[:,0],p,t0))<w/2; tg=np.mean(g[q,0]); L.append(('Gaia',t0+np.round((tg-t0)/(p/1440))*p/1440,b,max(e,.3)))
n=np.array([round((a[1]-t0)/(p/1440)) for a in L]); y=np.array([a[2] for a in L]); e=np.array([a[3] for a in L])
def line(y,deg=1): 
    c,C=np.polyfit(n/1e4,y,deg,w=1/e,cov='unscaled'); r=(y-np.polyval(c,n/1e4))/e; return c,C,(r*r).sum()
c,C,x2=line(y); sc=max(1,(x2/(len(n)-2))**.5); c2,C2,x22=line(y,2); P1=p+c[0]/1e4; j=-C[0,1]/C[0,0]*1e4; nr=int(round(j)); E=t0+nr*p/1440+(c[1]+c[0]*nr/1e4)/1440; sE=(C[1,1]+2*C[0,1]*nr/1e4+C[0,0]*(nr/1e4)**2)**.5*sc
print(k,'late (+) or early (-) by, minutes:',' '.join('%s %.2f+-%.2f'%(a[0],a[2],a[3]) for a in L)); print('  line chi2 %.1f for %d; curve chi2 %.1f'%(x2,len(n)-2,x22),'| period %.6f +- %.6f min, mid-eclipse %.5f +- %.5f'%(P1,C[0,0]**.5/1e4*sc,E,sE),'entry off by %.1f sigma in period'%((P[k]-P1)/(C[0,0]**.5/1e4*sc)))
m=round((4900-t0)/(p/1440)); pr=c[1]+c[0]*m/1e4; print('  1 June 2027: error %.2f min; entry differs by %.2f min'%(sc*(C[0,0]*(m/1e4)**2+2*C[0,1]*m/1e4+C[1,1])**.5,dt(t0+m*p/1440+pr/1440,P[k],T0[k])))
