"""Calcium line cores (magnetic activity) of HD 18220 against giants of the same colour, from the average Gaia spectra; and TESS-free variability."""
import json,os,numpy as np
from scipy.ndimage import gaussian_filter1d
L=json.load(open('lab.json'));W=np.arange(847,869.5,.025);T='5065286383666887680'
def sp(i):
    f=f'sp/{i}.csv'
    if not os.path.exists(f):return None
    a=np.genfromtxt(f,delimiter=',',skip_header=1,usecols=(2,3));k=np.isfinite(a[:,1]);y=gaussian_filter1d(np.interp(W,a[k,0],a[k,1]),1.5);return y/np.percentile(y,90)
Y={i:sp(i) for i in list(L)+[T]};Y={i:y for i,y in Y.items() if y is not None}
core=lambda y,l:y[np.abs(W-l)<.045].mean()
tw=[i for i in open('twins.txt').read().split() if i in Y];br=[i for i in open('bright.txt').read().split() if i in Y]
X=np.array([[1,L[i][0]-1.35,L[i][2]-.07,L[i][1]+.17] for i in tw]);x0=np.array([1,0,0,0.])
print('twins',len(tw),'bright',len(br))
for n,l in(('8500',850.035),('8544',854.444),('8664',866.452)):
    c=np.array([core(Y[i],l) for i in tw]);p=np.linalg.lstsq(X,c,rcond=None)[0];s=np.std(c-X@p)*np.sqrt(len(c)/(len(c)-4))
    print(n,'core twins %.3f scatter %.3f'%((x0@p),s),'| target %.3f = %+.1f sigma'%(core(Y[T],l),(core(Y[T],l)-x0@p)/s),'| UV-bright:',[(round(L[i][3],1),round((core(Y[i],l)-np.array([1,L[i][0]-1.35,L[i][2]-.07,L[i][1]+.17])@p)/s,1)) for i in br])
# whole line depth: light from a hidden star makes all lines of the giant shallower
for w in(.0,.05,.10):
  for name,k in(('all',(W>847.5)&(W<869)),('no calcium',(W>847.5)&(W<869)&(np.abs(W-850.035)>.9)&(np.abs(W-854.444)>1.2)&(np.abs(W-866.452)>1.2))):
    G=(lambda y:gaussian_filter1d(y,w/.025)) if w else (lambda y:y)
    nz=lambda y:y/np.percentile(y[k],90)
    M=np.array([nz(G(Y[i])) for i in tw]);z=[]
    st=lambda C,x,y:np.polyfit(1-(x@C)[k],1-y[k],1)[0]
    for j in range(len(tw)):
        C=np.linalg.lstsq(np.delete(X,j,0),np.delete(M,j,0),rcond=None)[0];z.append(st(C,X[j],M[j]))
    C=np.linalg.lstsq(X,M,rcond=None)[0];z=np.array(z)
    # target: also let its metallicity float, because weak lines depend on it
    y=nz(G(Y[T]));A_=np.c_[C[0]-1,C[1],C[2],C[3],np.ones(len(W))][k];
    print(f"smooth {w} nm, {name}: line strength twins {z.mean():.3f}+-{z.std():.3f} target {st(C,x0,y):.3f}; UV-bright",[round(st(C,np.array([1,L[i][0]-1.35,L[i][2]-.07,L[i][1]+.17]),nz(G(Y[i]))),3) for i in br])
