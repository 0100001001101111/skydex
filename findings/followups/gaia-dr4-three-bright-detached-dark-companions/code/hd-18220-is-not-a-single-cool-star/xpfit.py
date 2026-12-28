"""Warm light in the Gaia blue/red spectrum: target = giant (twins; colour, metallicity, brightness free) + share of an F/G dwarf (measured dwarfs)."""
import csv,json,os,numpy as np
csv.field_size_limit(10**9)
L=json.load(open('lab.json'));T='5065286383666887680'
def co(i):
    f=f'xp/{i}.csv'
    if not os.path.exists(f):return None
    r=next(csv.DictReader(open(f)));v=lambda k,n:np.array([float(x) for x in r[k].strip('()"').split(',')])[:n]
    b,p=v('bp_coefficients',22),v('rp_coefficients',22);return np.r_[b,p]/(b[0]+p[0])
Y={i:co(i) for i in list(L)+[T]};Y={i:y for i,y in Y.items() if y is not None}
tw=[i for i in open('twins.txt').read().split() if i in Y];br=[i for i in open('bright.txt').read().split() if i in Y]
D=[(float(r['phot_g_mean_mag'])+5*np.log10(float(r['parallax']))-10,float(r['bp_rp']),co(r['source_id'])) for r in csv.DictReader(open('dw.csv'))];D=[d for d in D if d[2] is not None]
# quality cut: four spectra have a broken flux scale (first two numbers far from all others)
med=np.median([Y[i][:2] for i in tw],0);tw=[i for i in tw if abs(Y[i][0]-med[0])<.011]
row=lambda i:np.array([1,L[i][0]-1.35,L[i][2]+.05,L[i][1]+.17])
X=np.array([row(i) for i in tw]);M=np.array([Y[i] for i in tw])
def fit(M,X,y,dw):
    C=np.linalg.lstsq(X,M,rcond=None)[0];R=M-X@C;n=len(M)-4;s2=(R**2).sum(0)/n
    U,sv,Vt=np.linalg.svd(R/np.sqrt(s2),full_matrices=False);V=np.zeros((len(y),len(y)))
    q=6;V=(Vt[:q].T*(sv[:q]**2/n))@Vt[:q]+np.eye(len(y))*.35+0        # shared twin-to-twin differences + private noise
    W=np.linalg.cholesky(np.linalg.inv(V)).T/np.sqrt(s2)
    A=np.c_[C.T,dw-C[0]];pr=np.zeros((3,5))
    for i,e in enumerate((.06,.25,.6)):pr[i,i+1]=1/e
    B=np.r_[W@A,pr];z=np.r_[W@y,np.zeros(3)];p=np.linalg.lstsq(B,z,rcond=None)[0];r=z-B@p
    return 100*p[4]/p[0],p[1:4],float(r@r)
def loo(dw,plant=0.):
    o=[]
    for j in range(len(tw)):
        X2=np.delete(X,j,0).copy();X2[:,1:]-=X[j,1:];y=(1-plant)*M[j]+plant*dw;o.append(fit(np.delete(M,j,0),X2,y,dw)[0])
    return np.array(o)
print('twins',len(tw),'bright',len(br),'dwarfs',len(D),'target',T in Y)
D.sort(key=lambda d:d[0])
for G in(3.65,4.0,4.4,4.8,5.3):
    g=[d for d in D if abs(d[0]-G)<.25]
    if not g:continue
    dw=np.mean([d[2] for d in g],0);z=loo(dw);t,q,x=fit(M,X,Y[T],dw);z3=loo(dw,.03)
    print(f"dwarf M_G {G} (colour {np.mean([d[1] for d in g]):.2f}, {len(g)}): twins {z.mean():+.2f}+-{z.std():.2f} %, 3% planted {z3.mean():.2f}, target {t:+.2f} % ({(t-z.mean())/z.std():+.1f} sigma; colour {q[0]:+.3f} metal {-.05+q[1]:+.2f}, misfit {x:.0f}); UV-bright",[(round(L[i][3],1),round(fit(M,X-np.r_[0,row(i)[1:]],Y[i],dw)[0],1)) for i in br])
