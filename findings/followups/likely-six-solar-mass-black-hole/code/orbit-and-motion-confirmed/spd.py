"""Do the 41 weak Gaia spectra move with the 148.75-day orbit? Likelihood of each visit against speed, then combined on the orbit from positions only."""
import csv,io,zipfile,glob,sys,numpy as np
from orbit import kepler,campbell
csv.field_size_limit(10**9)
ID='4306843262838331008';Cc=299792.458;V=np.arange(-600,601,10.)
TM={r['transit_id']:float(r['obs_time_rv']) for r in csv.DictReader(open(f'rv_{ID}.csv'))}
def load():
    z=zipfile.ZipFile('SP.zip');o=[]
    for n in z.namelist():
        a=list(csv.DictReader(io.StringIO(z.read(n).decode())));w=np.array([float(r['wavelength']) for r in a]);f=np.array([float(r['flux'] or 'nan') for r in a]);e=np.array([float(r['flux_error'] or 'nan') for r in a])
        k=np.isfinite(f)&np.isfinite(e)&(e>0)&(w>846.8)&(w<869.2)
        if k.sum()>300:o.append((2010+TM[a[0]['transit_id']]/365.25-2017.5,w[k],f[k],e[k]))
    return sorted(o,key=lambda x:x[0])
def tmpl(p,extra=0):
    a=np.genfromtxt(p,delimiter=',',skip_header=1,usecols=(2,3));k=np.isfinite(a[:,1]);w,f=a[k].T
    if extra:
        from scipy.ndimage import gaussian_filter1d;f=gaussian_filter1d(f,extra/8.75)
    return w,f
def like(S,T):
    L=np.zeros((len(S),len(V)));sc=[]
    for i,(t,w,f,e) in enumerate(S):
        x=(w-858)/11;c=[]
        for v in V:
            m=np.interp(w/(1+v/Cc),*T);A=np.c_[m,m*x]/e[:,None];p,r,*_=np.linalg.lstsq(A,f/e,rcond=None);c.append(np.sum((f/e-A@p)**2))
        c=np.array(c);s2=max(c.min()/(len(w)-3),1.);s2=c.min()/(len(w)-3);sc.append(s2);L[i]=-c/2/s2
    return L-np.median(L,1)[:,None],np.array(sc)
Z=np.load('chain.npy')
def shapes(n=300,seed=1):
    """from the positions alone: P,e,Tp phase, periastron angle, size -> speed curve of the host for a dark companion (sign open)"""
    rng=np.random.default_rng(seed);return OR[rng.integers(0,len(OR),n)]
def rvcurve(q,t):
    P,e,Tp,w,K=q[:5];E=kepler(2*np.pi*(((t-Tp)/P)%1),e);nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e);return np.cos(nu+w)+e*np.cos(w)
G=np.arange(-300,301,10.);KG=np.arange(-300,301,10.)
def grid(L,t,q):
    """mean likelihood over systemic speed (flat -300..300) for each K; K<0 is the other sky solution"""
    s=rvcurve(q,t);idx=np.arange(len(t));o=np.empty(len(KG))
    for i,K in enumerate(KG):
        v=G[:,None]+K*s;j=np.clip((v+600)/10,0,len(V)-1.001);a=j.astype(int);h=j-a
        l=(L[idx,a]*(1-h)+L[idx,a+1]*h).sum(1);o[i]=np.logaddexp.reduce(l)-np.log(len(G))
    return o
