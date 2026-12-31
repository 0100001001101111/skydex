"""OGLE-LMC-ECL-20045 in ASAS-SN, 2014 to today: lost light of both pairs in mJy, per year."""
import sys,csv,numpy as np
sys.argv=['x','20045']
import timing as T
from collections import defaultdict
b0,t0,y0=T.load(); ref=np.char.startswith(b0,'ogle')&(t0>7000)&(t0<11000); a,b=T.shapes(t0[ref],y0[ref]); fa,fb=1-10**(-.4*a),1-10**(-.4*b); F0={'g':4.6,'V':4.3}
D=defaultdict(list)
for r in csv.DictReader([l for l in open('d/asas_4657695018117070080.csv') if not l.startswith('#')]):
    try: t,f,e=float(r['bjd'])-2450000,float(r['flux']),float(r['flux_err'])
    except ValueError: continue
    if r['detected']=='1' and e<.6: D[r['band'],r['camera']].append((t,f,e))
def run(lo,hi,band,da=0,db=0):
    X=[];Y=[];W=[];j=0; cols=[]
    for (bd,cam),v in D.items():
        if bd!=band: continue
        v=np.array(v); v=v[(v[:,0]>=lo)&(v[:,0]<hi)]
        if len(v)<60: continue
        q=np.floor(v[:,0]*24).astype(int); u,i=np.unique(q,return_inverse=True); t=np.bincount(i,v[:,0])/np.bincount(i); f=np.array([np.median(v[i==z,1]) for z in range(len(u))]); med=np.array([np.median(f[np.abs(t-s)<25]) for s in t]); f=f-med; X.append(t);Y.append(f);W.append(np.full(len(t),1/(1.4826*np.median(np.abs(f)))))
    if not X: return None
    t,f,w0=map(np.concatenate,(X,Y,W)); M=np.c_[np.ones(len(t)),-F0[band]*np.interp((t-da)/T.PA%1,T.G,fa,period=1),-F0[band]*np.interp((t-db)/T.PB%1,T.G,fb,period=1)]; w=w0.copy()
    for _ in range(8): c=np.linalg.lstsq(M*w[:,None],f*w,rcond=None)[0]; r=(f-M@c)*w0; w=w0/np.sqrt(1+(r/2)**2)
    return c[1],c[2],len(t)
g=np.random.default_rng(1); O=[]
for band,lo,hi in [('V',6700,7350),('V',7350,7750),('V',7750,8400)]+[('g',x,x+365) for x in range(8370,11500,365)]:
    R=run(lo,hi,band)
    if R is None: continue
    ZA=[run(lo,hi,band,d,0)[0] for d in g.uniform(.17,.33,25)*T.PA]; ZB=[run(lo,hi,band,0,d)[1] for d in np.r_[g.uniform(.12,.4,13),g.uniform(.6,.88,12)]*T.PB]; print(band,'%.1f n %d A %.0f+-%.0f%% B %.0f+-%.0f%%'%(1995.8+(lo+hi)/2/365.25,R[2],100*R[0],100*np.std(ZA),100*R[1],100*np.std(ZB)))
