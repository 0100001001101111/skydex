"""two.py <n>: do Gaia's visit spectra hold a second star that moves the opposite way? No templates: two unknown spectra are solved for at once,
one moving with speed K1 and one with -K2, and the fit quality is mapped over K1 and K2."""
import scipy.sparse as sp
import sys,csv,io,zipfile,numpy as np
from fold import N,SH,tconj
csv.field_size_limit(10**9);Cc=299792.458
def load(i):
    TM={r['transit_id']:(float(r['obs_time_rv'])-1802.5,r['radial_velocity']) for r in csv.DictReader(open(f'rv_{i}.csv'))};z=zipfile.ZipFile(f'sp/{i}.EPOCH_SPECTRUM_RVS.csv');o=[]
    for n in z.namelist():
        a=list(csv.DictReader(io.StringIO(z.read(n).decode())));w=np.array([float(r['wavelength']) for r in a]);f=np.array([float(r['flux'] or 'nan') for r in a]);e=np.array([float(r['flux_error'] or 'nan') for r in a])
        k=np.isfinite(f)&np.isfinite(e)&(e>0)&(w>847)&(w<869)
        if k.sum()>300 and a[0]['transit_id'] in TM:
            m=np.average(f[k],weights=1/e[k]**2);o.append((TM[a[0]['transit_id']][0],w[k],f[k]/m,e[k]/m))
    return sorted(o,key=lambda x:x[0])
G0=np.log(845.5);DX=10/Cc;NG=int((np.log(870.5)-G0)/DX)+1
D2=np.diff(np.eye(NG),2,axis=0);PR=np.eye(NG)/.12**2+D2.T@D2/.12**2
def blocks(S,V):
    """per visit: design entries on the log-wavelength grid for speed V[i]"""
    o=[]
    for (t,w,f,e),v in zip(S,V):
        x=(np.log(w)-v/Cc-G0)/DX;j=np.clip(x.astype(int),0,NG-2);o.append((j,x-j))
    return o
def solve(S,V1,V2=None,gain=None):
    n=NG*(1 if V2 is None else 2);H=np.zeros((n,n));b=np.zeros(n);c=0
    B=[blocks(S,V1)]+([] if V2 is None else [blocks(S,V2)])
    for i,(t,w,f,e) in enumerate(S):
        x=(w-858)/11;P=np.c_[np.ones(len(w)),x,x*x]/e[:,None];Q,_=np.linalg.qr(P);y=f/e;y=y-Q@(Q.T@y);r=np.arange(len(w));ro=np.r_[tuple(r for _ in range(2*len(B)))];co=np.concatenate([np.r_[k*NG+bb[i][0],k*NG+bb[i][0]+1] for k,bb in enumerate(B)]);va=np.concatenate([np.r_[(1-bb[i][1])/e,bb[i][1]/e] for bb in B])
        A=sp.csr_matrix((va,(ro,co)),shape=(len(w),n));U=A.T@Q;H+=(A.T@A).toarray()-U@U.T;b+=A.T@y;c+=y@y
    for k in range(len(B)):H[k*NG:(k+1)*NG,k*NG:(k+1)*NG]+=PR
    L=np.linalg.cholesky(H);z=np.linalg.solve(L,b);s=np.linalg.solve(L.T,z);return c-z@z+2*np.log(np.diag(L)).sum(),s   # -2 ln evidence (up to a constant equal for all K2)
def speeds(i,S):
    o=N[i];t=np.array([s[0] for s in S]);x=dict(np.load('t0.npy',allow_pickle=True).item()).get(i) if 0 else None
    return -np.sin(2*np.pi*(t-tconj(o))/o['period']) # giant: phase 0 = nearest; just after it moves away => sign fixed below
if __name__=='__main__':
    i=list(SH)[int(sys.argv[1])];S=load(i);o=N[i];s=-speeds(i,S);K=o['semi_amplitude_primary'];sc=2.0
    base={k:solve(S,k*K*s)[0] for k in(-1.,.9,1.,1.1)};print(i,len(S),'spectra; median S/N per pixel %.1f'%np.median([np.median(f/e) for t,w,f,e in S]),'one star, K1 sign/scale:',{k:round((v-base[1.])/sc,1) for k,v in base.items()})
    g=np.arange(-60,201,10.);R=[];one=solve(S,K*s)[0]
    far=np.array([solve(S,K*s,-k*s)[0] for k in g]);print('  K2:  '+' '.join('%5d'%x for x in g));print('  gain:'+' '.join('%5.1f'%((np.median(far)-x)/2/sc) for x in far))
    np.save(f'two_{i[:4]}.npy',np.c_[g,far])
