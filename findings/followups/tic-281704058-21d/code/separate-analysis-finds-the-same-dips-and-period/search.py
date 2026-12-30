"""Blind search in the own scan, other phases, and random moments. usage: search.py <star>"""
import ctypes,numpy as np,pandas as pd,sys
from multiprocessing import Pool
P0,T0=21.135939,2793.2006; star=sys.argv[1] if len(sys.argv)>1 else 'T'
mad=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
k=pd.read_csv(f'scan_{star}.csv'); k['e']=np.maximum(k.formal,k.groupby('sector').depth.transform(mad)); k=k.sort_values('t')
G=1/72; t0=k.t.min(); N=int((k.t.max()-t0)/G)+2; D=np.full(N,np.nan); W=np.zeros(N); i=np.round((k.t-t0)/G).astype(int).values; D[i]=k.depth; W[i]=1/k.e**2; D=np.nan_to_num(D)
snr=np.clip(D*W**.5,-8,8); 
L=ctypes.CDLL('./fold.so'); PP=8*np.exp(np.arange(0,np.log(25/8),G/(N*G)))
def spec(a,least=3):
    """strongest stack over all phases for every period from 8 to 25 days; a = sigma per moment"""
    h=np.flatnonzero(W>0); f=lambda v:np.ascontiguousarray(v,float).ctypes.data_as(ctypes.c_void_p); z=np.zeros(len(PP)); j=np.zeros(len(PP),np.int32); c=j.copy(); v=[np.ascontiguousarray(q,float) for q in(h*G+G/2,a[h],W[h]**.5)]
    L.fold(len(h),*[q.ctypes.data_as(ctypes.c_void_p) for q in v],len(PP),PP.ctypes.data_as(ctypes.c_void_p),ctypes.c_double(G),least,z.ctypes.data_as(ctypes.c_void_p),j.ctypes.data_as(ctypes.c_void_p),c.ctypes.data_as(ctypes.c_void_p)); return np.stack([z,PP,j*G+t0,c],1)
def top(b,n=4):
    o=[]; b=b[np.argsort(-b[:,0])]
    for r in b:
        if all(abs(r[1]/q[1]-1)>.004 for q in o): o.append(r)
        if len(o)==n: break
    return o
SC=k.sector.values
def shuffled(seed):
    r=np.random.default_rng(seed); a=np.zeros(N); 
    for s in np.unique(SC): j=i[SC==s]; a[j]=np.roll(snr[j],r.integers(30,max(31,len(j)-30)))
    return spec(a[:])[:,0].max()
NS=45
if __name__=='__main__':
    off=np.arange(-P0/2,P0/2,G); v=[]
    for o in off:
        n=np.round((k.t-T0-o)/P0); h=np.abs(k.t-T0-o-n*P0); g=h<G/2+1e-6; q=k[g]; w=1/q.e**2; v.append((o,(w*q.depth).sum()/w.sum() if g.any() else np.nan,w.sum()**-.5 if g.any() else np.nan,g.sum()))
    v=np.array(v); z=v[:,1]/v[:,2]; far=(np.abs(v[:,0])>.12)&(v[:,3]>=5); print(star,'claimed period: at the claimed time %.1f sigma (%d moments); %d other phases with 5+ moments: highest %.1f, lowest %.1f, scatter %.2f'%(z[np.abs(v[:,0])<.012].max(),v[np.abs(v[:,0]).argmin(),3],far.sum(),z[far].max(),z[far].min(),mad(z[far])))
    b=spec(snr); print(star,'blind search 8-25 d:',' | '.join('%.4f d %.1f sigma (%d dips)'%(r[1],r[0],r[3]) for r in top(b)))
    if star=='T':
        with Pool(9) as p: s=np.array(p.map(shuffled,range(NS)))
        print(NS,'shuffled copies (dips left in): median %.1f, highest %.1f'%(np.median(s),s.max()))
